"""The transcription of the printed thesis is checked against the PDF."""

from idaho_ed import published


def test_every_printed_value_is_on_its_pdf_page():
    missing = published.check_against_pdf()
    assert missing.empty, missing.to_string()


def test_transcription_covers_every_table():
    values = published.load()
    assert len(values) == 177
    assert sorted(values['table'].unique()) == [
        '5.5', '6.1', '6.2', '6.3', '6.4', '6.5', '6.6'
    ]
    assert not values.duplicated(['table', 'row', 'statistic']).any()
