from idaho_ed import data


def test_every_file_matches_manifest():
    assert data.verify_all() == []


def test_thesis_master_shape():
    m = data.load_thesis_2016_master()
    assert m.shape == (8350, 113)
    assert sorted(m["year"].unique()) == list(range(2007, 2014))
