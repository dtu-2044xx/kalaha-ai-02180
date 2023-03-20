# Python version

We have used Python 3.10.10 during development, and this is also the version we have tested our program with.

# Setup the virtual environment

Be in our projects root folder and run:

`python3 -m venv venv/`

Activate venv

**Windows:** `.\venv\Scripts\Activate.ps1`

**Unix / macOS:** `source venv/bin/activate`

Install our library
`python -m pip install --editable library/`

# Run the game

In order to run the game using our console UI it is neccesarry to be in the `frontends` directory.

`cd frontends`

Our program uses a CLI in order to start the game and set parameters. The possible parameters can be seen by running:

`python -m console -h `

## Examples

### Play against our alpha-beta AI:

(The up player is the AI and gets the first turn. The bottom player is the human.)

`python -m console`

### Play against our random AI:

`python -m console -D human -U random`

### Play against our minimax AI with 6 starting marbles:

`python -m console -U human -D minimax --marbles 6`

### Play against another human (hotseat multiplayer), where clearing your side gives the opponent's marbles to them:

`python -m console -U human -D human --clear-collect-off`
