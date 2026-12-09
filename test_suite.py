import os

import pytest

import kraut

TEST_DICT = {"Test": 0, "Me": 1}


def test_round_trip_dict(tmp_path):
    file_path = tmp_path / "test_dict.pkl.bz2"
    kraut.write_compressed(file_path, TEST_DICT)
    assert kraut.read_compressed(file_path) == TEST_DICT


@pytest.mark.parametrize(
    "data",
    [
        [1, 2.5, "three"],
        {"nested": {"set": {1, 2}, "tuple": (3, 4)}},
        b"\x00\xffbytes",
        None,
        "x" * 100_000,
    ],
    ids=["list", "nested", "bytes", "none", "long-string"],
)
def test_round_trip_other_data(tmp_path, data):
    file_path = tmp_path / "data.pkl.bz2"
    kraut.write_compressed(file_path, data)
    assert kraut.read_compressed(file_path) == data


def test_output_is_bz2_compressed(tmp_path):
    file_path = tmp_path / "data.pkl.bz2"
    data = "x" * 100_000
    kraut.write_compressed(file_path, data)
    raw = file_path.read_bytes()
    assert raw.startswith(b"BZh")
    assert len(raw) < 1_000


def test_creates_missing_directories(tmp_path):
    file_path = tmp_path / "a" / "b" / "c" / "data.pkl.bz2"
    kraut.write_compressed(file_path, TEST_DICT)
    assert kraut.read_compressed(file_path) == TEST_DICT


def test_relative_path_without_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    kraut.write_compressed("data.pkl.bz2", TEST_DICT)
    assert (tmp_path / "data.pkl.bz2").exists()
    assert kraut.read_compressed("data.pkl.bz2") == TEST_DICT


def test_string_paths_work(tmp_path):
    file_path = os.path.join(str(tmp_path), "data.pkl.bz2")
    kraut.write_compressed(file_path, TEST_DICT)
    assert kraut.read_compressed(file_path) == TEST_DICT


def test_overwrites_existing_file(tmp_path):
    file_path = tmp_path / "data.pkl.bz2"
    kraut.write_compressed(file_path, TEST_DICT)
    kraut.write_compressed(file_path, [1, 2, 3])
    assert kraut.read_compressed(file_path) == [1, 2, 3]


def test_file_not_exist(tmp_path):
    with pytest.raises(FileNotFoundError):
        kraut.read_compressed(tmp_path / "IAmDefinitelyNotHere")
