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

        teamEmbed = discord.Embed(
            title="Admin Team Manager",
            description="Manage the Team database here."
        )

        idText = ""
        teamNameText = ""
        teamOwnerText = ""
        allTeams: list[Team] = self.bot.teamManager.getTeams()
        for team in allTeams:
            idText += f"\n{team.ID}"
            teamNameText += f"\n{team.name}"
            ownerName = await interaction.client.fetch_user(int(team.ownerID))
            teamOwnerText += f"\n{ownerName}"
        teamEmbed.add_field(
            name="ID:",
            value=idText
        )
        teamEmbed.add_field(
            name="Name:",
            value=teamNameText
        )
        teamEmbed.add_field(
            name="Owner:",
            value=teamOwnerText
        )

        teamView = discord.ui.View(timeout=300)

        await interaction.response.send_message(embed=teamEmbed)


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
