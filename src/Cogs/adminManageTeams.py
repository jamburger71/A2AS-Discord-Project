from Classes.team import Team
import discord
from discord import app_commands
from discord.ext import commands
import logging

from Classes.myBot import MyBot
from areyousure import AreYouSure


class AdminManageTeams(commands.Cog):

    def __init__(self, bot: MyBot):
        self.bot: MyBot = bot

    async def cog_load(self):
        logging.info("AdminManageTeams cog loaded successfully.")

    @app_commands.command(name="adminmanageteams")
    @app_commands.checks.has_role("Moderator")
    async def adminmanageteams(self, interaction: discord.Interaction):

        manageContainer = discord.ui.Container()

        manageContainer.add_item(
            discord.ui.TextDisplay(
                content="## Admin Manage Teams"
            )
        )
        manageContainer.add_item(
            discord.ui.TextDisplay(
                content="Manage the Team database here."
            )
        )
        manageContainer.add_item(discord.ui.Separator())

        codeBlockText = "```ID   NAME            OWNER     \n"
        allTeams: list[Team] = self.bot.teamManager.getTeams()
        for team in allTeams:
            codeBlockText += f"{team.ID:<4} {team.name:<15} {self.bot.get_user(int(team.ownerID))}\n"
        codeBlockText += "```"
        manageContainer.add_item(
            discord.ui.TextDisplay(content=codeBlockText)
        )

        buttonBar = discord.ui.ActionRow()
        buttonBar.add_item(editTeamButton(self.bot))
        manageContainer.add_item(buttonBar)

        teamView = discord.ui.LayoutView(timeout=300)
        teamView.add_item(manageContainer)

        await interaction.response.send_message(view=teamView)


class editTeamButton(discord.ui.Button):

    def __init__(self, bot: MyBot):

        self.bot: MyBot = bot
        super().__init__(label="Edit Team")

    async def callback(self, interaction: discord.Interaction):

        await interaction.response.send_modal(editTeamModal(self.bot))


class editTeamModal(discord.ui.Modal):

    def __init__(self, bot: MyBot):

        self.bot: MyBot = bot
        super().__init__(title="Choose team to edit")

        self.teamID = discord.ui.TextInput(
            label="Team ID",
            placeholder="..."
        )
        self.add_item(self.teamID)

    async def on_submit(self, interaction: discord.Interaction):

        try:
            int(self.teamID.value)
        except ValueError:
            await interaction.response.send_message("Invalid team ID: Must be a number.")
            return
        team: Team | None = self.bot.teamManager.getTeamByID(int(self.teamID.value))
        if team is None:
            await interaction.response.send_message(f"Team with ID {self.teamID.value} not found.")
            return
        teamViewContainer = discord.ui.Container()
        teamViewContainer.add_item(
            discord.ui.TextDisplay(f"# Editing {team.name} (ID: {team.ID})")
        )
        if team.car is not None:
            teamCar = self.bot.carManager.getCar(int(team.car)).asName()
        else:
            teamCar = "None"
        if team.engine is not None:
            teamEngine = self.bot.engineManager.getEngine(int(team.engine)).asName()
        else:
            teamEngine = "None"
        if team.driverOne is not None:
            driverOne = self.bot.driverManager.getDriver(team.driverOne).fullName()
        else:
            driverOne = "None"
        if team.driverTwo is not None:
            driverTwo = self.bot.driverManager.getDriver(team.driverTwo).fullName()
        teamViewContainer.add_item(discord.ui.Separator())
        teamText = f"```Description: {team.desc}\n"
        f"Nationality: {team.nationality}\n"
        f"Owner: {self.bot.get_user(int(team.ownerID))} ({team.ownerID})/n"
        f"Car: {teamCar}\n"
        f"Engine: {teamEngine}\n"
        f"Driver 1: {driver}\n"
        f"Driver 2: {driver}\n"


async def setup(bot: MyBot):

    print(f"Loading {AdminManageTeams.__name__} cog...")
    await bot.add_cog(AdminManageTeams(bot))
