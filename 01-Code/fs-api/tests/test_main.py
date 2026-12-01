import main


def test_main_prints_the_default_greeting(capsys):
    main.main()
    assert capsys.readouterr().out == "Hello from fs-api!\n"
