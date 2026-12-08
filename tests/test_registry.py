from registry import tool_registry, addition, multiplication, subtraction, list_available_files, load_files

def test_tool_registry():
   assert tool_registry == {
        "addition": addition,
        "multiplication": multiplication,
        "subtraction": subtraction,
        "list_available_files": list_available_files,
        "load_files": load_files,
    }