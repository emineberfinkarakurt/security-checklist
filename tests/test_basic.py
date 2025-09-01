from src.seccheck.checks.basic import check_os, check_python_version

def test_check_os():
    result = check_os()
    assert result.id == "OS001"
    assert "İşletim Sistemi" in result.title

def test_check_python_version():
    result = check_python_version()
    assert result.id == "Py001"
    assert "Python" in result.title
