# Discord Server Assistant

## Table of contents
* [Table of contents](#table-of-contents)
* [Short app description](#short-app-description)
* [Before installation](#before-installation)
* [Prerequisites](#prerequisites)
* [Repository setup](#repository-setup)
* [Bot settings](#bot-settings)
* [Usage](#usage)


## Short app description

This discord bot helps server owner and admins with managing Discord server <br>
All commands are listed in help command <br>
All you have to do to check them is write on server channel `dsa help`, where `dsa` is bot prefix <br>
If you have changed it, you can use your prefix

## Before installation
First decide if you want to have bot and database in containers or only database <br>
If you picked first option you can skip mostly everything in this file and jump to [Bot Settings](#bot-settings)

## Prerequisites

This project uses python 3.12

### Docker
Full project can be run in containers, or only it's database <br>
You need to have `Docker` installed on your computer

### pipx
[`pipx`](https://pipx.pypa.io/stable/) helps you install and run python applications

#### Debian / Ubuntu / Mint

```shell
sudo apt update
sudo apt install pipx
pipx ensurepath
```

#### Windows

```shell
pip install pipx
python -m pipx ensurepath
```

### Poetry

This project manages its dependencies using [poetry](https://python-poetry.org/docs/)

#### Linux / Windows

```shell
pipx install poetry
```

### PostgreSQL binaries

#### Debian / Ubuntu / Mint

If you have some errors, you might want to run this command

```shell
sudo apt update && sudo apt install libpq-dev
```

## Repository setup

### Linux / Windows

Setup virtual environment

```shell
poetry config virtualenvs.in-project true --local
```

#### Linux

```shell
source .venv/bin/activate
```

#### Windows

```shell
.venv\Scripts\Activate
```

or

```shell
.\.venv\Scripts\Activate
```

Install dependencies

```shell
poetry install
```

You can also run
```shell
poetry install --with dev
```

```shell
poetry install --with test
```

But not necessarily

## Bot settings

All settings that you might want to change are in `.env` file <br>
Most important thing is to put a Discord bot token in `.env` as it is mentioned before <br>
<br>
First thing you might want to do is set if bot will download images that users post in channels, <br>
If you want this option turned on you set `DOWNLOAD_IMAGES` as `True` in `.env` <br>
<br>
Second thing you might want to change is bot prefix <br>
If you don't like to have `dsa` as bot prefix, feel free to change it to something different

## Usage

Create `.env` file, copy from `.env.example` file and insert your Discord bot token

### Only database in container

Remember to comment right `POSTGRES_HOST` in `.env` file

Create container

```shell
docker compose up
```

Upgrade database migration (run this command in `src`)

```shell
alembic upgrade head
```

Run Bot

```shell
python src/bot.py
```

### Database and Bot both in containers

Remember to comment right `POSTGRES_HOST` in `.env` file

Create containers

```shell
docker compose -f compose.local-build.yaml build --no-cache
```

Run Bot and Database

```shell
docker compose -f compose.local-build.yaml up
```

