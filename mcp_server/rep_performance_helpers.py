import statistics
from typing import List, Dict, Any

# --------------------
# Atomic modular helpers
# --------------------
def sort_by_won_acv(reps: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Sort reps by Won_ACV descending"""
    return sorted(reps, key=lambda x: x.get("Won_ACV", 0), reverse=True)

def calc_avg_win_rate(reps: List[Dict[str, Any]]) -> float:
    """Calculate average win rate = sum(Won_ACV)/sum(Pursued_ACV)"""
    total_won = sum(r.get("Won_ACV", 0) for r in reps)
    total_pursued = sum(r.get("Pursued_ACV", 0) for r in reps)
    return total_won / total_pursued if total_pursued else 0.0

def calc_median_pursued_acv(reps: List[Dict[str, Any]]) -> float:
    """Median of Pursued_ACV"""
    values = [r.get("Pursued_ACV", 0) for r in reps]
    return statistics.median(values) if values else 0.0

# --------------------
# Helpers for tools
# --------------------
def get_top_performers(data: Dict[str, Any], cutoff: float = 0.3333) -> List[Dict[str, Any]]:
    """
    Get top performers based on cumulative percentage of win total
    until cutoff is reached (default = top 33%).
    """
    reps = sort_by_won_acv(data["reps"])
    top = []
    cumulative = 0
    for r in reps:
        cumulative += r.get("cumulativePercOfWinTotal", 0)
        top.append(r)
        if cumulative >= cutoff:
            break
    return top

def get_high_potential_underperformers(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    High potential = reps with below-median Pursued_ACV but above 80% win rate of top performers.
    """
    top_performers = get_top_performers(data)
    avg_win_rate = calc_avg_win_rate(top_performers)
    wr_threshold = avg_win_rate * 0.8
    median_acv = calc_median_pursued_acv(data["reps"])

    high_potential = []
    for r in data["reps"]:
        pursued = r.get("Pursued_ACV", 0)
        winrate = r.get("Overall_Win_Rate_From_Suspect", 0)
        if pursued <= median_acv and winrate >= wr_threshold:
            high_potential.append(r)
    return high_potential

def get_pipeline_burners(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Pipeline burners = reps with above-median Pursued_ACV but below total win rate.
    """
    median_acv = calc_median_pursued_acv(data["reps"])
    total_wr = data["aggregates"]["total"].get("Overall_Win_Rate_From_Suspect", 0)

    burners = []
    for r in data["reps"]:
        pursued = r.get("Pursued_ACV", 0)
        winrate = r.get("Overall_Win_Rate_From_Suspect", 0)
        if pursued >= median_acv and winrate < total_wr:
            burners.append(r)
    return burners
