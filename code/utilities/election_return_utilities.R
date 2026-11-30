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
  "BLANK VOTE", "BLANK VOTES", "UNDERVOTES", "VOID", "VOID VOTE", "SPOILED"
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

  leftover <- out$candidate[grepl("BLANK VOTE|UNDER ?VOTE|OVER ?VOTE|VOID|SPOIL", out$candidate)]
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

#' D+R cross-nominee rule (Nov 27, 2026)
#'
#' A chamber-year is excluded from the party comparison when candidates
#' nominated by both the Democratic and the Republican party hold at least
#' CROSS_NOMINEE_SHARE_THRESHOLD of the vote, or a share at least as large as
#' the D-R margin among all other candidates (so they could flip it).
#' Candidates' minor-party lines count toward their major party (fusion rule).
CROSS_NOMINEE_SHARE_THRESHOLD <- 0.01

#' One row per State-Year with D+R cross-nominees: their number and vote share,
#' the D-R margin among all other candidates, and whether the rule excludes the
#' chamber-year. Expects the columns make_bp_prop_table() builds (State, Year,
#' Party_Simplified, .cross).
cross_nominee_rule_table <- function(df) {
  df %>%
    group_by(Year, State, office_district, district, candidate) %>%
    mutate(.party = case_when(
      any(Party_Simplified == "Democrat")   ~ "Democrat",
      any(Party_Simplified == "Republican") ~ "Republican",
      TRUE                                  ~ "Other"
    )) %>%
    group_by(State, Year) %>%
    summarise(
      n_cross     = n_distinct(paste(office_district, district, candidate)[.cross]),
      cross_votes = sum(votes[.cross], na.rm = TRUE),
      total_votes = sum(votes, na.rm = TRUE),
      dem_votes   = sum(votes[!.cross & .party == "Democrat"], na.rm = TRUE),
      rep_votes   = sum(votes[!.cross & .party == "Republican"], na.rm = TRUE),
      .groups = "drop"
    ) %>%
    filter(n_cross > 0) %>%
    mutate(
      cross_share = cross_votes / total_votes,
      dr_margin   = abs(dem_votes - rep_votes) / total_votes,
      excluded    = cross_share >= CROSS_NOMINEE_SHARE_THRESHOLD | cross_share >= dr_margin
    )
}

#' Stop unless the skip file and data/misc./cross_nominee_party.xlsx agree with
#' the cross-nominee rule for this office:
#'   1. every chamber-year the rule excludes has Skip? = TRUE;
#'   2. no skip row gives cross-nominees as its reason for a chamber-year the
#'      rule keeps (or one with no cross-nominees in the returns);
#'   3. in a kept chamber-year that is not skipped for another reason, every
#'      cross-nominee has an assigned party;
#'   4. every assignment for this office matches a cross-nominee in a kept
#'      chamber-year (catches name or district typos).
check_cross_nominee_rule <- function(df, race_col, skip_conditions,
                                     cross_nominee_party = NULL) {
  rule <- cross_nominee_rule_table(df)
  rule$skipped <- mapply(
    function(st, yr) should_skip_race(st, as.numeric(yr), race_col, skip_conditions),
    rule$State, rule$Year
  )
  fmt <- function(x) paste(x, collapse = "; ")
  problems <- character(0)

  # 1. Excluded by the rule but not skipped
  bad <- rule %>% filter(excluded, !skipped)
  if (nrow(bad) > 0) problems <- c(problems, paste0(
    "excluded by the rule but not skipped: ",
    fmt(sprintf("%s %s (%.2f%% of the vote, D-R margin %.2f)", bad$State, bad$Year,
                100 * bad$cross_share, 100 * bad$dr_margin))))

  # 2. Skipped for cross-nominees although the rule keeps the chamber-year
  xnom_skips <- skip_conditions %>%
    filter(Race == race_col, `Skip?` == TRUE,
           grepl("nominated by both the Democratic and Republican", Reason)) %>%
    transmute(State, Year = as.character(Year))
  bad <- xnom_skips %>%
    filter(Year %in% unique(df$Year)) %>%
    anti_join(rule %>% filter(excluded), by = c("State", "Year"))
  if (nrow(bad) > 0) problems <- c(problems, paste0(
    "skipped for D+R cross-nominees but the rule keeps them (or none are in the returns): ",
    fmt(paste(bad$State, bad$Year))))

  # 3. Kept and not skipped: every cross-nominee needs an assigned party
  kept <- rule %>% filter(!excluded, !skipped) %>% select(State, Year)
  bad <- df %>%
    filter(PrimaryParty == "Cross-nominated") %>%
    semi_join(kept, by = c("State", "Year")) %>%
    distinct(State, Year, candidate)
  if (nrow(bad) > 0) problems <- c(problems, paste0(
    "cross-nominees with no entry in data/misc./cross_nominee_party.xlsx: ",
    fmt(paste(bad$State, bad$Year, bad$candidate))))

  # 4. Every assignment for this office must match a kept cross-nominee
  if (!is.null(cross_nominee_party) && nrow(cross_nominee_party) > 0) {
    this_office <- unique(df$office)
    matched <- df %>%
      filter(.cross) %>%
      semi_join(rule %>% filter(!excluded), by = c("State", "Year")) %>%
      distinct(State, Year, office_district, candidate)
    bad <- cross_nominee_party %>%
      filter(office %in% this_office,
             as.character(year) %in% unique(df$Year)) %>%
      transmute(State = toupper(state), Year = as.character(year),
                office_district, candidate) %>%
      anti_join(matched, by = c("State", "Year", "office_district", "candidate"))
    if (nrow(bad) > 0) problems <- c(problems, paste0(
      "assignments that match no kept cross-nominee (excluded chamber-year, or a name or district typo): ",
      fmt(paste(bad$State, bad$Year, bad$candidate))))
  }

  if (length(problems) > 0) {
    stop(paste0("D+R cross-nominee rule (", race_col, "):\n- ",
                paste(problems, collapse = "\n- ")))
  }
  invisible(rule)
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

  # The 1% rule, checked against the skip file and the assignment file
  if (!is.null(race_col) && !is.null(skip_conditions)) {
    check_cross_nominee_rule(df, race_col, skip_conditions, cross_nominee_party)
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
# fix_suffix_position("SANFORD D. BISHOP, JR.")  # FIRST LAST, SUFFIX (2024 House file)
# Should return: "SANFORD D. BISHOP JR."
fix_suffix_position <- function(x) {
  suffix_pattern <- "(JR\\.?|II|III|IV|SR\\.?)"

  # FIRST LAST, SUFFIX: the only comma is before the suffix. Drop it so that
  # humaniformat::format_reverse() does not read the suffix as a first name
  # ("JR. SANFORD D. BISHOP").
  x <- str_replace(
    x,
    regex(paste0("^([^,]+\\s[^,]+),\\s*", suffix_pattern, "\\s*$"), ignore_case = TRUE),
    "\\1 \\2"
  )
  # LAST, FIRST... SUFFIX (no comma before suffix); case-insensitive so that
  # "Pallone, Frank Jr." also becomes "Pallone Jr., Frank", not "Frank Jr. Pallone".
  x <- str_replace(
    x,
    regex(paste0("^([^,]+),\\s*(.+?)\\s+", suffix_pattern, "\\s*$"), ignore_case = TRUE),
    "\\1 \\3, \\2"
  )
  x
}

