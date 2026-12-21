from Classes.team import Team
import discord
from discord import app_commands, Interaction
from discord.ext import commands
import logging

from Classes.myBot import MyBot
from areyousure import AreYouSure


class AdminManageTeams(commands.Cog):

    def __init__(self, bot: MyBot):
        self.bot: MyBot = bot

    async def cog_load(self):
        logging.info("AdminManageTeams cog loaded successfully.")

    @app_commands.command(name="adminkeyvals")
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
        team = self.bot.teamManager.getTeamByID(int(self.teamID.value))


async def setup(bot: MyBot):

    print(f"Loading {AdminManageTeams.__name__} cog...")
    await bot.add_cog(AdminManageTeams(bot))
