"""Every file is intact and the master has the expected shape."""

from idaho_ed import data


def test_every_file_matches_manifest():
    assert not data.verify_all()


def test_thesis_master_shape(master):
    assert master.shape == (8350, 113)
    assert sorted(master['year'].unique()) == list(range(2007, 2014))
    assert sorted(master['grade'].unique()) == list(range(3, 13))
    assert not master.duplicated(['dist', 'year', 'grade']).any()
