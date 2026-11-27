def calculate_error_budget(
    slo_percentage:float,
    total_requests: int = 1_000_000,
    windows_days:int =30
) -> dict:
    error_budget_pct = round(100.0 - slo_percentage, 6)
    error_budget_ratio =error_budget_pct / 100.0

    total_minutes = windows_days * 24 *60
    allowed_downtime_minutes= round(total_minutes * error_budget_ratio, 2)
    allowed_failed_requests = int(total_requests * error_budget_ratio)
    return {
        "slo": slo_percentage,
        "error_budget_pct": error_budget_pct,
        "downtime_minutes": allowed_downtime_minutes,
        "failed_requests":allowed_failed_requests,
        "windows_days":windows_days,
        "total_requests" : total_requests,

    }

def print_report(metrics: dict) -> None:
    print(f"---Error Budget Report ({metrics['slo']} SLO)---")
    print(f"Error Budget: {metrics['error_budget_pct']}%")
    print(f"Time-Based:   {metrics['downtime_minutes']} minutes (over {metrics['windows_days']} days)")
    print(f"Request-Based: {metrics['failed_requests']:,} failed requests (out of {metrics['total_requests']:,})")

if __name__ == "__main__":
    results = calculate_error_budget(slo_percentage=99.9, total_requests=1_000_000, windows_days=30)
    print_report(results)
