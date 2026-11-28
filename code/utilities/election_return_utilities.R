## Calculate party/candidate proportions
calculate_state_level_party_proportions <- function(data) {
  major_parties <- c("DEM", "REP")
  
  # Step 1: Determine the main party affiliation for each candidate
  data <- data %>%
    group_by(state, year, candidate) %>%
    mutate(
      main_party = {
        # Check if a candidate is affiliated with both major parties
        if (all(major_parties %in% party_simplified)) {
          stop(paste("Error: Candidate", candidate, "is affiliated with both DEM and REP."))
        } else if (any(party_simplified %in% major_parties)) {
          # If affiliated with a major party, assign the major party
          party_simplified[party_simplified %in% major_parties][1]
        } else {
          # Otherwise, assign as "OTHER"
          "OTHER"
        }
      }
    ) %>%
    ungroup()
  
  # Step 2: Summarize candidate votes by state, year, and main party
  grouped_data <- data %>%
    group_by(state, year, office, main_party) %>%
    summarise(votes = sum(candidatevotes, na.rm = TRUE), .groups = "drop")
  
  # Step 3: Calculate total votes by state, year, office
  total_votes_data <- grouped_data %>%
    group_by(state, year, office) %>%
    summarise(total_votes = sum(votes, na.rm = TRUE), .groups = "drop")
  
  # Step 4: Calculate the proportion of votes for each main party
  proportions <- grouped_data %>%
    left_join(total_votes_data, by = c("state", "year", "office")) %>%
    mutate(proportion = votes / total_votes) %>%
    select(state, year, office, main_party, proportion) %>%
    pivot_wider(names_from = main_party, values_from = proportion, values_fill = list(proportion = 0)) %>%
    # Ensure all required columns are present
    mutate(DEM = ifelse(is.na(DEM), 0, DEM),
           REP = ifelse(is.na(REP), 0, REP),
           OTHER = ifelse(is.na(OTHER), 0, OTHER))
  
  # Step 5: Rename columns to match the specified output format
  output_df <- proportions %>%
    rename(Year = year,
           State = state,
           Office = office,
           DEM_Proportion = DEM,
           REP_Proportion = REP,
           OTHER_Proportion = OTHER) %>%
    arrange(Year, State, Office)
  
  return(output_df)
}

calculate_cand_num_proportions <- function(df) {
  # Step 1: Process candidates with a 'cand_num'
  df_with_number <- df %>%
    filter(!is.na(cand_num)) %>%
    mutate(
      proportion = candidatevotes / totalvotes,
      candidate_name = candidate
    ) %>%
    select(
      office, state, district, year, candidate_name, cand_num, party_detailed, party_simplified, candidatevotes, totalvotes, proportion
    )
  
  # Step 2: Process candidates without a 'cand_num'
  df_without_number <- df %>%
    filter(is.na(cand_num)) %>%
    group_by(year, state, office, district) %>%
    summarise(
      candidatevotes = sum(candidatevotes),
      totalvotes = max(totalvotes),
      candidate_name = "Other Candidates",
      party_detailed = "Various",
      party_simplified = "OTHER",
      cand_num = NA,
      .groups = 'drop'
    ) %>%
    mutate(
      proportion = candidatevotes / totalvotes
    ) %>%
    select(
      office, state, district, year, candidate_name, cand_num, 
      party_detailed, party_simplified, candidatevotes, totalvotes, proportion
    )
  
  # Step 3: Combine both dataframes
  combined_df <- bind_rows(df_with_number, df_without_number) %>%
    arrange(year, state, desc(cand_num), candidate_name)
  
  return(combined_df)
}

calculate_party_proportions <- function(df) {
  df %>%
    group_by(year, state, office, district, party_detailed, party_simplified) %>%
    summarise(
      candidatevotes = sum(candidatevotes),
      totalvotes = max(totalvotes),
      .groups = "drop"
    ) %>%
    mutate(
      proportion = candidatevotes / totalvotes
    ) %>%
    arrange(year, state, office, district, desc(proportion))
}



## Reclaculate totalvotes
recalculate_total_votes <- function(data, level) {
  
  if (level == "statewide") {
    # Group by state, year, and office
    candidate_votes <- data %>%
      group_by(state, year, office) %>%
      summarise(candidate_votes_total = sum(candidatevotes, na.rm = TRUE), .groups = "drop")
    
    # Join the candidate votes with the original data to update totalvotes
    updated_data <- data %>%
      left_join(candidate_votes, by = c("state", "year", "office")) %>%
      mutate(totalvotes = candidate_votes_total) %>%
      select(-candidate_votes_total)
    
  } else if (level == "district") {
    # Group by state, year, office, and district
    candidate_votes <- data %>%
      group_by(state, year, office, district) %>%
      summarise(candidate_votes_total = sum(candidatevotes, na.rm = TRUE), .groups = "drop")
    
    # Join the candidate votes with the original data to update totalvotes
    updated_data <- data %>%
      left_join(candidate_votes, by = c("state", "year", "office", "district")) %>%
      mutate(totalvotes = candidate_votes_total) %>%
      select(-candidate_votes_total)
    
  } else {
    # Throw an error if the level parameter is incorrect
    stop("Error: Enter either 'statewide' or 'district' for the level parameter")
  }
  
  return(updated_data)
}

## Presidential returns: keep only votes cast for a candidate (write-ins and
## scattering included) and recompute totalvotes, so the benchmark denominator
## matches the CES side, where respondents who did not vote in the race are dropped.
## Drops blank, under-, over- and void-vote rows. Two state-years merge blanks with
## write-ins in one row; those are corrected from the certified state returns:
##   - MA 2008/2012 "BLANK VOTE/SCATTERING" is the state's Blanks line only
##     (22,010 and 16,429); "All Others" is already the OTHER row
##     (electionstats.state.ma.us).
##   - NY 2008 "BLANK VOTE/SCATTERING" = Blank 80,236 + Void 988 + Scattering 3,613;
##     NY 2012 "BLANK VOTE/VOID VOTE/SCATTERING" = Blank 49,913 + Void 4,250 +
##     Scattering 9,076. The row is replaced by Scattering only
##     (NYS Board of Elections, results.elections.ny.gov contests 3509 and 2385).
## Nevada's "None of these candidates" is a ballot option and is kept.
president_nonvote_rows <- c(
  "OVER VOTE", "OVERVOTE", "OVERVOTES", "OVER VOTES",
  "BLANK VOTE", "BLANK VOTES", "UNDERVOTES", "VOID", "VOID VOTE"
)

drop_president_nonvotes <- function(returns_data) {
  ny_fix <- tibble::tribble(
    ~year, ~state,      ~candidate,                        ~scattering,
    2008,  "NEW YORK",  "BLANK VOTE/SCATTERING",           3613,
    2012,  "NEW YORK",  "BLANK VOTE/VOID VOTE/SCATTERING", 9076
  )
  ma_drop <- tibble::tribble(
    ~year, ~state,          ~candidate,
    2008,  "MASSACHUSETTS", "BLANK VOTE/SCATTERING",
    2012,  "MASSACHUSETTS", "BLANK VOTE/SCATTERING"
  )
  found <- dplyr::semi_join(returns_data, dplyr::bind_rows(ny_fix, ma_drop),
                            by = c("year", "state", "candidate"))
  stopifnot(nrow(found) == 4)

  out <- returns_data %>%
    dplyr::left_join(ny_fix, by = c("year", "state", "candidate")) %>%
    dplyr::mutate(
      candidatevotes = dplyr::if_else(is.na(scattering), candidatevotes, scattering),
      candidate      = dplyr::if_else(is.na(scattering), candidate, "SCATTERING")
    ) %>%
    dplyr::select(-scattering) %>%
    dplyr::anti_join(ma_drop, by = c("year", "state", "candidate")) %>%
    dplyr::filter(!candidate %in% president_nonvote_rows) %>%
    dplyr::group_by(year, state, office, district) %>%
    dplyr::mutate(totalvotes = sum(candidatevotes, na.rm = TRUE)) %>%
    dplyr::ungroup()

  leftover <- out$candidate[grepl("BLANK VOTE|UNDER ?VOTE|OVER ?VOTE|VOID", out$candidate)]
  if (length(leftover) > 0) stop("Unhandled non-vote rows: ", paste(unique(leftover), collapse = ", "))
  out
}

## Collapse fusion lines: a candidate who appears on a major-party line and on
## minor-party lines (NY Working Families, Conservative, Independence) gets one
## row with the summed votes and the major party, so those votes count for the
## candidate and the major party instead of "Other Candidates" / OTHER. Matches
## the rule the House, Senate, Governor and state-office tables already follow.
## Candidates with no DEM/REP line are left unchanged.
collapse_fusion_lines <- function(returns_data) {
  keys <- c("year", "state", "office", "district", "candidate")
  flagged <- returns_data %>%
    group_by(across(all_of(keys))) %>%
    mutate(
      .has_dem = any(party_simplified == "DEM"),
      .has_rep = any(party_simplified == "REP")
    ) %>%
    ungroup()
  both <- flagged %>% filter(.has_dem & .has_rep)
  if (nrow(both) > 0) {
    stop("Candidate on both DEM and REP lines: ",
         paste(unique(both$candidate), collapse = ", "))
  }
  fused <- flagged %>% filter(.has_dem | .has_rep)
  summed <- fused %>%
    group_by(across(all_of(keys))) %>%
    summarise(.votes = sum(candidatevotes, na.rm = TRUE), .groups = "drop")
  major_rows <- fused %>%
    filter(party_simplified %in% c("DEM", "REP")) %>%
    group_by(across(all_of(keys))) %>%
    slice_max(candidatevotes, n = 1, with_ties = FALSE) %>%
    ungroup() %>%
    left_join(summed, by = keys) %>%
    mutate(candidatevotes = .votes) %>%
    select(-.votes)
  bind_rows(major_rows, flagged %>% filter(!(.has_dem | .has_rep))) %>%
    select(-.has_dem, -.has_rep)
}

assign_president_candidate_numbers <- function(returns_data) {
  returns_data %>%
    collapse_fusion_lines() %>%
    mutate(
      cand_num = case_when(
        party_simplified == "DEM" & year %notin% c(2008, 2016) ~ 1,
        party_simplified == "REP" & year %notin% c(2008, 2016) ~ 2,
        party_simplified == "DEM" & year %in% c(2008, 2016) ~ 2,
        party_simplified == "REP" & year %in% c(2008, 2016) ~ 1,
        TRUE ~ NA_real_
      )
    ) %>%
    relocate(cand_num, .after = party_simplified)
}

#' Statewide party shares for state offices (State House, State Senate, AG, SoS)
#'
#' Fusion rule: a candidate's minor-party lines (Working Families, Independent,
#' Conservative, ...) count toward that candidate's one major party.
#'
#' D+R cross-nominees (a candidate nominated by BOTH the Democratic and the
#' Republican party, either as separate lines or as a combined label such as
#' "Dem/Rep") are not covered by the fusion rule. Per the Nov 2026 rule, such a
#' chamber-year is excluded in skip_conditions_final.xlsx when the
#' cross-nominees hold >= 1% of the vote or could flip the D-R margin. Below
#' that, each cross-nominee is assigned the party listed in
#' data/misc./cross_nominee_party.xlsx (their registered party). A
#' cross-nominee who is neither assigned nor in a skipped race stops the run.
#'
#' @param df Returns for one office.
#' @param race_col CES party variable for this office (e.g. "ST_REP_PARTY_rc"),
#'   used with skip_conditions for the cross-nominee check.
#' @param skip_conditions skip_conditions_final.xlsx as read in analysisHQ.Rmd.
#' @param cross_nominee_party data/misc./cross_nominee_party.xlsx.
make_bp_prop_table <- function(df, race_col = NULL, skip_conditions = NULL,
                               cross_nominee_party = NULL) {
  
  # ------------------------------------------------------------------
  # 1. Basic normalization
  # ------------------------------------------------------------------
  df <- df %>%
    mutate(
      election_date = as.Date(as.POSIXct(election_date, tz = "UTC")),
      Year = format(election_date, "%Y"),
      State = toupper(state)
    )
  
  # ------------------------------------------------------------------
  # 2. Party classification (STRICT: Democrat / Republican / Other)
  # ------------------------------------------------------------------
  df <- df %>%
    mutate(
      Party_Detailed = party_original,
      Party_Simplified = case_when(
        party_simplified == "Democrat"   ~ "Democrat",
        party_simplified == "Republican" ~ "Republican",
        TRUE                             ~ "Other"
      )
    )
  
  # Now assign PrimaryParty (fusion rule; D+R cross-nominees handled below)
  po_lower <- tolower(as.character(df$party_original))
  df$.dr_label <- !is.na(po_lower) & grepl("dem", po_lower) & grepl("rep", po_lower)
  df <- df %>%
    group_by(Year, State, office_district, district, candidate) %>%
    mutate(
      .cross = (any(Party_Simplified == "Democrat") &
                  any(Party_Simplified == "Republican")) | any(.dr_label),
      PrimaryParty = case_when(
        .cross ~ "Cross-nominated",
        any(Party_Simplified == "Democrat") ~ "Democrat",
        any(Party_Simplified == "Republican") ~ "Republican",
        TRUE ~ "Other"
      )
    ) %>%
    ungroup()

  # Below-threshold cross-nominees: use the assigned (registered) party
  if (!is.null(cross_nominee_party) && nrow(cross_nominee_party) > 0) {
    assigned <- cross_nominee_party %>%
      transmute(
        State = toupper(state),
        Year = as.character(year),
        office_district,
        candidate,
        .assigned = assigned_party
      ) %>%
      distinct()
    df <- df %>%
      left_join(assigned, by = c("State", "Year", "office_district", "candidate")) %>%
      mutate(PrimaryParty = if_else(.cross & !is.na(.assigned), .assigned, PrimaryParty)) %>%
      select(-.assigned)
  }

  # Any cross-nominee still unassigned must be in a skipped race
  unresolved <- df %>%
    filter(PrimaryParty == "Cross-nominated") %>%
    distinct(State, Year, office_district, candidate)
  if (nrow(unresolved) > 0 && !is.null(race_col) && !is.null(skip_conditions)) {
    unresolved$skipped <- mapply(
      function(st, yr) should_skip_race(st, as.numeric(yr), race_col, skip_conditions),
      unresolved$State, unresolved$Year
    )
    live <- unresolved %>% filter(!skipped)
    if (nrow(live) > 0) {
      stop(paste0(
        "D+R cross-nominee(s) in a race that is not skipped (", race_col, "): ",
        paste(unique(paste(live$State, live$Year, live$candidate, sep = " ")), collapse = "; "),
        ". Add a skip row (>= 1% of the vote or could flip the D-R margin) ",
        "or an entry in data/misc./cross_nominee_party.xlsx."
      ))
    }
  }
  # Unassigned cross-nominees (skipped races only) are tallied as Other
  df <- df %>%
    mutate(PrimaryParty = if_else(PrimaryParty == "Cross-nominated", "Other", PrimaryParty)) %>%
    select(-.cross, -.dr_label)
  
  
  # ------------------------------------------------------------------
  # 3. Compute total votes per State-Year
  # ------------------------------------------------------------------
  df <- df %>%
    group_by(State, Year) %>%
    mutate(TotalVotesInState = sum(votes, na.rm = TRUE)) %>%
    ungroup()
  
  # ------------------------------------------------------------------
  # 4. Aggregate by State-Year-PrimaryParty
  # ------------------------------------------------------------------
  statewise_results <- df %>%
    group_by(State, Year, PrimaryParty) %>%
    summarise(
      PrimaryPartyVotes = sum(votes, na.rm = TRUE),
      TotalVotesInState = first(TotalVotesInState),
      .groups = "drop"
    ) %>%
    mutate(
      Proportion = PrimaryPartyVotes / TotalVotesInState
    )
  
  # ------------------------------------------------------------------
  # 5. Final formatting
  # ------------------------------------------------------------------
  final_df <- statewise_results %>%
    mutate(
      District = "statewide",
      Cand_Num = case_when(
        PrimaryParty == "Democrat"   ~ 1,
        PrimaryParty == "Republican" ~ 2,
        TRUE                         ~ NA_real_
      ),
      Candidate = case_when(
        PrimaryParty == "Democrat"   ~ "Democratic Candidates",
        PrimaryParty == "Republican" ~ "Republican Candidates",
        TRUE                         ~ "Various Candidates"
      ),
      Party_Simplified = case_when(
        PrimaryParty == "Democrat"   ~ "DEM",
        PrimaryParty == "Republican" ~ "REP",
        TRUE                         ~ "OTHER"
      ),
      Party_Detailed = PrimaryParty,
      Total_Votes = TotalVotesInState
    ) %>%
    select(
      State,
      District,
      Year,
      Candidate,
      Cand_Num,
      Party_Detailed,
      Party_Simplified,
      Total_Votes,
      Proportion
    )
  
  return(final_df)
}

candidate_level_BP_statewide_offices <- function(df) {
  
  df_clean <- df %>%
    mutate(
      Year = year(election_date),
      District = "statewide",
      
      Party_Detailed = party_original,
      Party_Simplified = case_when(
        party_simplified == "Democrat"   ~ "Democrat",
        party_simplified == "Republican" ~ "Republican",
        TRUE                             ~ "Other"
      )
    )
  
  # 1. Sum votes by candidate (handles fusion candidates)
  summed <- df_clean %>%
    group_by(Year, state, office, District, candidate) %>%
    summarise(
      Candidate_Votes = sum(votes, na.rm = TRUE),
      .groups = "drop"
    )
  
  # 2. Pick party from row with MOST votes
  top_party <- df_clean %>%
    group_by(Year, state, office, District, candidate) %>%
    slice_max(votes, n = 1, with_ties = FALSE) %>%   # <-- FIX IS HERE
    select(
      Year, state, office, District, candidate,
      Party_Detailed, Party_Simplified
    )
  
  # 3. Compute total votes per race
  total_votes <- summed %>%
    group_by(Year, state, office, District) %>%
    summarise(
      Total_Votes = sum(Candidate_Votes, na.rm = TRUE),
      .groups = "drop"
    )
  
  # 4. Combine everything
  cleaned <- summed %>%
    left_join(top_party,
              by = c("Year", "state", "office", "District", "candidate")) %>%
    left_join(total_votes,
              by = c("Year", "state", "office", "District")) %>%
    mutate(Proportion = Candidate_Votes / Total_Votes) %>%
    rename(
      State = state,
      Office = office,
      Candidate = candidate
    ) %>%
    select(
      Office, State, District, Year, Candidate,
      Party_Detailed, Party_Simplified,
      Candidate_Votes, Total_Votes, Proportion
    )
  
  return(cleaned)
}

# fix_suffix_position("BIDEN, JOSEPH R. JR.")
# Should return: "BIDEN JR., JOSEPH R."
fix_suffix_position <- function(x) {
  suffix_pattern <- "(JR\\.?|II|III|IV|SR\\.?)"
  
  # Match: LAST, FIRST... SUFFIX (no comma before suffix)
  x <- str_replace(
    x,
    paste0("^([^,]+),\\s*(.+?)\\s+", suffix_pattern, "\\s*$"),
    "\\1 \\3, \\2"
  )
  x
}

