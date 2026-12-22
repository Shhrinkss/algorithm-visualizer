from main import main


def test_sort_cli_with_values(capsys):
    exit_code = main(
        ["sort", "--algorithm", "bubble", "--values", "5,2,8,1", "--delay", "0"]
    )
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "█" in output
    assert "Sorted: [1, 2, 5, 8]" in output


def test_sort_cli_with_size_and_seed(capsys):
    exit_code = main(
        ["sort", "--algorithm", "quick", "--size", "6",
         "--seed", "7", "--delay", "0"]
    )
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "Sorted:" in output


def test_path_cli_sample_grid(capsys):
    exit_code = main(["path", "--algorithm", "astar"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "Visited cells:" in output
    assert "Path length:" in output
    assert "*" in output


def test_path_cli_accepts_a_star_spelling(capsys):
    exit_code = main(["path", "--algorithm", "a*"])
    assert exit_code == 0
    assert "astar pathfinding" in capsys.readouterr().out
