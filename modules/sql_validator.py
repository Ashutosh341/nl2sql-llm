import re


class SQLValidator:

    def validate(self, sql, question):

        errors = []

        sql_upper = sql.upper()

        # ----------------------------------------
        # Rule 1: Aggregate inside WHERE
        # ----------------------------------------

        where_match = re.search(
            r"\bWHERE\b(.*?)(?:\bGROUP BY\b|\bHAVING\b|\bORDER BY\b|\bLIMIT\b|$)",
            sql_upper,
            re.DOTALL
        )

        if where_match:

            where_clause = where_match.group(1)

            aggregate_functions = [
                "SUM(",
                "COUNT(",
                "AVG(",
                "MIN(",
                "MAX("
            ]

            for function in aggregate_functions:

                if function in where_clause:

                    errors.append(
                        f"{function[:-1]} is being used inside WHERE. "
                        "Aggregate conditions should normally use HAVING."
                    )

        # ----------------------------------------
        # Rule 2: Date condition in HAVING
        # ----------------------------------------

        having_match = re.search(
            r"\bHAVING\b(.*?)(?:\bORDER BY\b|\bLIMIT\b|$)",
            sql_upper,
            re.DOTALL
        )

        if having_match:

            having_clause = having_match.group(1)

            date_columns = [
                "ORDER_DATE",
                "DATE",
                "TRANSACTION_DATE"
            ]

            date_operators = [
                ">=",
                "<=",
                " BETWEEN ",
                ">"
            ]

            has_date_condition = any(
                column in having_clause
                for column in date_columns
            )

            has_aggregate = any(
                function in having_clause
                for function in ["SUM(", "COUNT(", "AVG("]
            )

            if has_date_condition and has_aggregate:

                errors.append(
                    "A date filter appears in HAVING together with "
                    "an aggregate condition. If the date defines "
                    "which rows contribute to the aggregate, move "
                    "the date filter to WHERE."
                )

        # ----------------------------------------
        # Rule 3: Q2 validation
        # ----------------------------------------

        question_upper = question.upper()

        if "Q2" in question_upper:

            if "2026" in question_upper:

                correct_start = "2026-04-01"
                correct_end = "2026-07-01"

                if correct_start not in sql:
                    errors.append(
                        "Q2 2026 should start from 2026-04-01."
                    )

                if correct_end not in sql:
                    errors.append(
                        "Q2 2026 should end before 2026-07-01."
                    )

        # ----------------------------------------
        # Rule 4: Total/cumulative requirement
        # ----------------------------------------

        total_keywords = [
            "TOTAL",
            "CUMULATIVE",
            "COMBINED",
            "OVERALL"
        ]

        if any(word in question_upper for word in total_keywords):

            if "SUM(" not in sql_upper:

                errors.append(
                    "The question indicates a total/cumulative "
                    "value, but SUM() was not found."
                )

        return errors