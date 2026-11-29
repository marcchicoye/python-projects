from main import main


def test_main_s_execute(capsys):
    main()
    assert capsys.readouterr().out != ""
