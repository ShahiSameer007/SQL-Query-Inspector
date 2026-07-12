EXCELLENT = "Excellent"
GOOD = "Good"
SLOW = "Slow"
RISKY = "Risky"


def detect_query_type(query):
    """Detect the SQL query type."""

    query = query.strip().upper()

    if query.startswith("SELECT"):
        return "SELECT"
    elif query.startswith("INSERT"):
        return "INSERT"
    elif query.startswith("UPDATE"):
        return "UPDATE"
    elif query.startswith("DELETE"):
        return "DELETE"
    elif query.startswith("CREATE"):
        return "CREATE"
    elif query.startswith("ALTER"):
        return "ALTER"
    elif query.startswith("DROP"):
        return "DROP"

    return "UNKNOWN"


# ---------- Rule Functions ----------

def check_select_star(query, result):
    if "SELECT *" in query:
        result["assessment"] = SLOW
        result["insights"].append(
            "Retrieves all columns. This may transfer unnecessary data on wide tables."
        )


def check_order_by(query, result):
    if "ORDER BY" in query:
        result["assessment"] = SLOW
        result["insights"].append(
            "Uses ORDER BY. Sorting large datasets may increase execution time."
        )


def check_multiple_joins(query, result):
    join_count = query.count("JOIN")

    if join_count:
        result["insights"].append(
            f"Contains {join_count} JOIN operation(s)."
        )

        if join_count >= 3:
            result["assessment"] = SLOW


def check_like_wildcard(query, result):
    if "LIKE '%" in query:
        result["assessment"] = SLOW
        result["insights"].append(
            "Leading wildcard in LIKE may reduce index effectiveness."
        )


def check_limit(query, query_type, result):
    if query_type == "SELECT" and "LIMIT" not in query:
        result["insights"].append(
            "No LIMIT clause detected. Large result sets may be returned."
        )


def check_delete_without_where(query, query_type, result):
    if query_type == "DELETE" and "WHERE" not in query:
        result["assessment"] = RISKY
        result["insights"].append(
            "DELETE statement has no WHERE clause and may remove every row."
        )


def check_update_without_where(query, query_type, result):
    if query_type == "UPDATE" and "WHERE" not in query:
        result["assessment"] = RISKY
        result["insights"].append(
            "UPDATE statement has no WHERE clause and may modify every row."
        )


def check_drop(query_type, result):
    if query_type == "DROP":
        result["assessment"] = RISKY
        result["insights"].append(
            "DROP permanently removes a database object."
        )


def check_distinct(query, result):
    if "DISTINCT" in query:
        result["assessment"] = SLOW
        result["insights"].append(
            "Uses DISTINCT. Removing duplicates may require additional processing."
        )


def check_multiple_or(query, result):
    if query.count(" OR ") >= 2:
        result["assessment"] = SLOW
        result["insights"].append(
            "Multiple OR conditions detected. Consider whether IN(...) improves readability."
        )


# ---------- Main Analyzer ----------

def analyze_query(query):

    query_type = detect_query_type(query)
    query_upper = query.upper()

    result = {
        "query_type": query_type,
        "assessment": GOOD,
        "insights": []
    }

    check_select_star(query_upper, result)
    check_order_by(query_upper, result)
    check_multiple_joins(query_upper, result)
    check_like_wildcard(query_upper, result)
    check_limit(query_upper, query_type, result)
    check_delete_without_where(query_upper, query_type, result)
    check_update_without_where(query_upper, query_type, result)
    check_drop(query_type, result)
    check_distinct(query_upper, result)
    check_multiple_or(query_upper, result)

    if not result["insights"]:
        result["assessment"] = EXCELLENT
        result["insights"].append(
            "No notable observations detected."
        )

    return result