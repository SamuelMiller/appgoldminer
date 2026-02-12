"""CSV export builder."""

import csv
import io


def build_csv(apps):
    """Build a CSV file from a list of AppCardDTO objects.

    Returns a StringIO object ready for download.
    """
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(
        [
            "App ID",
            "Title",
            "Developer",
            "Rating",
            "Installs",
            "Reviews",
            "Genre",
            "Goldmine",
        ]
    )
    for app in apps:
        writer.writerow(
            [
                app.app_id,
                app.title,
                app.developer,
                app.score,
                app.min_installs,
                app.reviews,
                app.genre,
                "Yes" if app.is_goldmine else "No",
            ]
        )
    output.seek(0)
    return output
