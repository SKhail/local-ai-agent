import pytest
import tools
from tools import multiplication, addition, subtraction, list_available_files, load_files


# Variations of outputs to test multiplication function 
@pytest.mark.parametrize("a, b, expected", [
    (5, 5, 25),
    (0, 50, 0),
    (-4, -5, 20)
])
def test_multiplication(a, b, expected):

 result = multiplication(a, b)

 assert result == expected

# Variations of outputs to test addition function 
@pytest.mark.parametrize("a, b, expected", [
    (66, 5, 71),
    (210, 45, 255),
    (-210, -9, -219)
])
def test_addition(a, b, expected):
    
    result = addition(a, b)

    assert result == expected


# Variations of outputs to test subtraction function 
@pytest.mark.parametrize("a, b, expected", [
    (5, 5, 0),
    (50, 20, 30),
    (-20, -9, -11)
])
def test_subtraction(a, b, expected):
   # Act
   result = subtraction(a, b)

   assert result == expected


@pytest.fixture
def sample_folder(tmp_path):
   # setup the fake files path names and the file
   fake_file1 = (tmp_path / "sales.csv").touch()
   fake_file2 = (tmp_path / "stock.txt").touch()

   return tmp_path


def test_list_available_file(sample_folder, monkeypatch):

   monkeypatch.setattr(tools, "DOC_PATH", sample_folder)
   
   result = list_available_files()

   assert len(result) == 2
   assert "sales.csv" in result
   assert "stock.txt" in result

@pytest.fixture
def csv_folder(tmp_path, monkeypatch):
    # Redirect DOC_PATH right inside the fixture so every test gets it automatically!
    monkeypatch.setattr(tools, "DOC_PATH", tmp_path)

    # Valid CSV with real columns and rows
    valid_csv = tmp_path / "sales.csv"
    valid_csv.write_text("item,price\nApple,1.50\nBanana,0.75\n")

    # Empty CSV (headers only, no data rows -> triggers read_file.empty)
    empty_csv = tmp_path / "empty.csv"
    empty_csv.write_text("item,price\n")

    # Unsupported file type
    bad_file = tmp_path / "notes.pdf"
    bad_file.write_text("some pdf text")

    return tmp_path


def test_load_files_success(csv_folder):
    result = tools.load_files("sales.csv")

    # Check that pandas summary stats & column names are in the output string
    assert isinstance(result, str)
    assert "item" in result
    assert "price" in result
    assert "count" in result

def test_load_files_unsupported_extension(csv_folder):
    result = tools.load_files("notes.pdf")
    assert result == "Error only .csv and .txt files are supported"

def test_load_files_empty(csv_folder):
    result = tools.load_files("empty.csv")
    assert result == "Error The file is empty"

def test_load_files_missing_file(csv_folder):
    result = tools.load_files("does_not_exist.csv")
    assert result is None