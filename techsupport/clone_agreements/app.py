from typing import Annotated

import typer
from cli.core.accounts.app import get_active_account, get_or_create_accounts
from cli.core.console import console
from mpt_api_client.mpt_client import MPTClient

app = typer.Typer(
    name="agreements", help="Adobe VIP Marketplace pricing utility commands."
)


def find_account(account_id):
    accounts = get_or_create_accounts()

    return next((acc for acc in accounts if acc.id == account_id), None)


@app.command(
    name="clone", help="Does nothing but gets agreement from MPT and prints its id."
)
def clone(
    to_account_id: Annotated[
        str,
        typer.Argument(),
    ],
    agreement_id: Annotated[
        str,
        typer.Option("--agreement-id", "-agr", help="MPT Agreement Id to clone to"),
    ],
):
    active_account = get_active_account()
    mpt_client = MPTClient.from_config(active_account.token, active_account.environment)

    to_account = find_account(to_account_id)
    to_account_mpt_client = MPTClient.from_config(
        to_account.token,
        to_account.environment,
    )

    agreement_first_account = mpt_client.commerce.agreements.get(agreement_id)
    agreement_second_account = to_account_mpt_client.commerce.agreements.get(
        agreement_id
    )

    console.print(
        f"Found agreement: {agreement_first_account.id} and {agreement_second_account.id}"
    )
