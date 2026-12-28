import pandas as pd

from pbiotools.misc import pandas_utils


def test_xlsx_round_trip(tmp_path):
    filename = str(tmp_path / "report.xlsx")
    data = pd.DataFrame({"item": ["pencils", "pens"], "count": [3, 5]})

    pandas_utils.write_df(data, filename, sheet="Inventory", index=False)
    result = pandas_utils.read_df(filename, sheet="Inventory")

    pd.testing.assert_frame_equal(result, data)


def test_xlsx_writer_limits_sheet_name(tmp_path):
    filename = str(tmp_path / "report.xlsx")
    data = pd.DataFrame({"count": [3, 5]})
    sheet = "A sheet name longer than 31 characters"

    with pd.ExcelWriter(filename) as writer:
        pandas_utils.write_df(data, writer, sheet=sheet, index=False)

    result = pandas_utils.read_df(filename, sheet=sheet[:31])
    pd.testing.assert_frame_equal(result, data)
