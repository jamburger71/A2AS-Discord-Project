
import discord
from discord import app_commands
from discord.ext import commands
import logging

from areyousure import AreYouSure
import helpers
from Classes.myBot import MyBot
from Classes.team import Team
from Classes.driver import Driver
from Classes.car import Car
from Classes.engine import Engine
from Classes.sponsor import Sponsor
from Classes.primarySponsor import PrimarySponsor
from Classes.result import Result
from Classes.season import Season
from standingsManager import StandingsManager


class MyTeam(commands.Cog):

    def __init__(self, bot: MyBot):
        self.bot = bot

    async def cog_load(self):
        logging.info("MyTeam cog loaded successfully.")

    @app_commands.command(name="myteam")
    async def myteam(self, interaction: discord.Interaction):

        team: Team | None = self.bot.teamManager.getTeamByOwner(interaction.user.id)
        if team is None:
            logging.info(f"No team found for user {interaction.user.id}")
            noTeamEmbed = discord.Embed(
                title = "You don't own a team!",
                description = "If there are available team slots, you can use /registerteam to set up your team."
            )
            await interaction.response.send_message(embed = noTeamEmbed)
        else:
            await interaction.response.send_message(view=MyTeamLayout(self.bot, team))


class MyTeamLayout(discord.ui.LayoutView):
    
    def __init__(self, bot, team: Team):

        super().__init__()
        self.bot = bot
        self.team = team
        bigContainer = discord.ui.Container()
        
        titleSection = discord.ui.Section(
            discord.ui.TextDisplay(
                f"#{team.name} - Team Management\n"
                f"Nationality: {team.nationality}\n"
                f"Owner: {bot.get_user(team.ownerID)}\n"
            ),
            accessory = discord.ui.Button(label = "Manage Team Details", style = discord.ButtonStyle.primary, custom_id = "manage_team")
        )
        titleSection.accessory.callback = self.on_team_click
        bigContainer.add_item(titleSection)
        
        car = bot.carManager.getCar(team.car)
        engine = bot.engineManager.getEngine(team.engine)
        if car is not None:
            carText = f"{car.manufacturer} - {car.name}"
        else:
            carText = "No Car"
        if engine is not None:
            engineText = f"{engine.manufacturer} - {engine.model}"
        else: 
            engineText = "No Engine"
        
        vehicleSection = discord.ui.Section(
            discord.ui.TextDisplay(
                f"**Car:** {carText}\n"
                f"**Engine:** {engineText}\n"
                f"**Upgrades:** Drag: {team.dragUpgrades}, Weight: {team.weightUpgrades}\n"
            ),
            accessory = discord.ui.Button(label = "Manage Car", style = discord.ButtonStyle.primary, custom_id = "manage_car")
        )
        vehicleSection.accessory.callback = self.on_car_click
        bigContainer.add_item(vehicleSection)
        
        driverOne = bot.driverManager.getDriver(team.driverOne)
        driverTwo = bot.driverManager.getDriver(team.driverTwo)
        if driverOne is not None:
            driverOneText = f"{driverOne.ID} - {driverOne.firstName} {driverOne.lastName}"
        else:
            driverOneText = "No Driver Signed"
        if driverTwo is not None:
            driverTwoText = f"{driverTwo.ID} - {driverTwo.firstName} {driverTwo.lastName}"
        else:
            driverTwoText = "No Driver Signed"
        
        driverSection = discord.ui.Section(
            discord.ui.TextDisplay(
                f"**Driver 1:** {driverOneText}\n"
                f"**Driver 2:** {driverTwoText}\n"
            ),
            accessory = discord.ui.Button(label = "Manage Drivers", style = discord.ButtonStyle.primary, custom_id = "manage_drivers")
        )
        driverSection.accessory.callback = self.on_drivers_click
        bigContainer.add_item(driverSection)
        
        primarySponsor = bot.primarySponsorManager.getSponsor(team.primarySponsor)
        secondarySponsor1 = bot.secondarySponsorManager.getSponsor(team.secondarySponsor1)
        secondarySponsor2 = bot.secondarySponsorManager.getSponsor(team.secondarySponsor2)
        secondarySponsor3 = bot.secondarySponsorManager.getSponsor(team.secondarySponsor3)
        if primarySponsor is not None:
            primarySponsorText = f"{primarySponsor.name} - Race Pay: £{primarySponsor.racePay}\n"
            f"Bonus Requirement: {primarySponsor.getRewardText()}\n"
            f"Bonus Payout: £{primarySponsor.targetReward}"
        else:
            primarySponsorText = "No Primary Sponsor"
        if secondarySponsor1 is not None:
            secondarySponsor1Text = f"{secondarySponsor1.name} - Race Pay: £{secondarySponsor1.racePay}"
        else:
            secondarySponsor1Text = "No Secondary Sponsor 1"
        if secondarySponsor2 is not None:
            secondarySponsor2Text = f"{secondarySponsor2.name} - Race Pay: £{secondarySponsor2.racePay}"
        else:
            secondarySponsor2Text = "No Secondary Sponsor 2"
        if secondarySponsor3 is not None:
            secondarySponsor3Text = f"{secondarySponsor3.name} - Race Pay: £{secondarySponsor3.racePay}"
        else:
            secondarySponsor3Text = "No Secondary Sponsor 3"
        
        sponsorSection = discord.ui.Section(
            discord.ui.TextDisplay(
                f"**Primary Sponsor:** {primarySponsorText}\n"
                f"**Secondary Sponsor 1:** {secondarySponsor1Text}\n"
                f"**Secondary Sponsor 2:** {secondarySponsor2Text}\n"
                f"**Secondary Sponsor 3:** {secondarySponsor3Text}\n"
            ),
            accessory = discord.ui.Button(label = "Manage Sponsors", style = discord.ButtonStyle.primary, custom_id = "manage_sponsors")
        )
        sponsorSection.accessory.callback = self.on_sponsors_click
        bigContainer.add_item(sponsorSection)
        
        self.add_item(bigContainer)

    async def on_team_click(self, interaction: discord.Interaction):
        
        return
    
    async def on_car_click(self, interaction: discord.Interaction):
        
        return
    
    async def on_drivers_click(self, interaction: discord.Interaction):
        
        driversEmbed = discord.Embed(
            title = "Manage Drivers",
            description = "Hire, fire and check your driver stats here."
        )
        driversView = discord.ui.View(timeout = 300)
        
        if self.team.driverOne is not None:
            driver1 = self.bot.driverManager.getDriver(self.team.driverOne)
            currentStats = StandingsManager.getDriverPositionAndPoints(self.bot, driver1.ID)
            if currentStats is None:
                currentStats = ("N/A", 0)
            driversEmbed.add_field(
                name = f"{driver1.firstName} {driver1.lastName}",
                value = f"""
                Age: {driver1.age}
                Nationality: {driver1.nationality}
                Current Position: {currentStats[0]} (Points: {currentStats[1]})
                ### Stats:
                Qualifying Pace: {driver1.qualiPace}
                Race Pace: {driver1.racePace}
                Wet Weather Pace: {driver1.wetPace}
                Tyre Management: {driver1.tyreManagement}
                Aggressiveness: {driver1.aggressiveness}
                Defending: {driver1.defending}
                ### Contract:
                Cost: £{driver1.contractCost}/Season
                Expires: End Of Season"""
            )
            driversView.add_item(fireDriverButton(1, self.team, driver1, self.bot))
        else:
            driversEmbed.add_field(
                name = "No Driver Signed",
                value = "You can hire one with the button below."
            )
            driversView.add_item(hireDriverButton(1, self.team, self.bot))
        if self.team.driverTwo is not None:
            driver2 = self.bot.driverManager.getDriver(self.team.driverTwo)
            currentStats = self.bot.standingsManager.getDriverPositionAndPoints(driver2.ID)
            if currentStats is None:
                currentStats = ("N/A", 0)
            driversEmbed.add_field(
                name = f"{driver2.firstName} {driver2.lastName}",
                value = f"""
                Age: {driver2.age}
                Nationality: {driver2.nationality}
                Current Position: {currentStats[0]} (Points: {currentStats[1]})
                ### Stats:
                Qualifying Pace: {driver2.qualiPace}
                Race Pace: {driver2.racePace}
                Wet Weather Pace: {driver2.wetPace}
                Tyre Management: {driver2.tyreManagement}
                Aggressiveness: {driver2.aggressiveness}
                Defending: {driver2.defending}
                ### Contract:
                Cost: £{driver2.contractCost}/Season
                Expires: End Of Season"""
            )
            driversView.add_item(fireDriverButton(2, self.team, driver2, self.bot))
        else:
            driversEmbed.add_field(
                name = "No Driver Signed",
                value = "You can hire one with the button below."
            )
            driversView.add_item(hireDriverButton(2, self.team, self.bot))

        await interaction.response.send_message(embed = driversEmbed, view = driversView)
    
    async def on_sponsors_click(self, interaction: discord.Interaction):
        
        return


class hireDriverButton(discord.ui.Button):

    def __init__(self, driverSlot: int, team: Team, bot):

        super().__init__(label = f"Hire Driver for Slot {driverSlot}")
        self.driverSlot = driverSlot
        self.team = team
        self.bot = bot

    async def callback(self, interaction: discord.Interaction):

        allDrivers = self.bot.driverManager.getDrivers()
        allTeams = self.bot.teamManager.getTeams()
        takenDrivers = []
        for team in allTeams:
            if team.driverOne is not None:
                takenDrivers.append(team.driverOne)
            if team.driverTwo is not None:
                takenDrivers.append(team.driverTwo)
        self.availableDrivers = [driver for driver in allDrivers if driver.ID not in takenDrivers]
        self.pages = (len(self.availableDrivers) // 10) + 1
        self.pageEmbeds = []
        for page in range(self.pages):
            embed = discord.Embed(
                title = "Available Drivers",
                description = f"Page {page+1} of {self.pages}"
            )
            for i in range(10):
                if (page*10)+i == len(self.availableDrivers): break
                driver: Driver = self.availableDrivers[(page*10)+i]
                driverAvg = (driver.qualiPace + driver.racePace + driver.wetPace + driver.tyreManagement + driver.aggressiveness + driver.defending)/6
                embed.add_field(
                    name = f" {driver.ID} | {driver.firstName} {driver.lastName}",
                    value = f"""QPACE: {driver.qualiPace} RPACE: {driver.racePace} WPACE: {driver.wetPace}
                    TYRE: {driver.tyreManagement} AGG: {driver.aggressiveness} DEF: {driver.defending}
                    AVG: {driverAvg} COST: {driver.contractCost}"""
                )
            self.pageEmbeds.append(embed)
        if self.pageEmbeds == []:
            self.pageEmbeds.append(discord.Embed(title = "No Drivers Available", description = "There are no drivers available to hire at this time."))
        self.pageView = discord.ui.View()
        self.currentPage = 0
        await interaction.response.send_message(embed = self.pageEmbeds[self.currentPage], view = self.pageView)
        
        @discord.ui.button(label="Previous Page", style=discord.ButtonStyle.green, disabled=self.currentPage==0)
        async def previous_button(self, interaction: discord.Interaction, button: discord.ui.Button):
            
            self.currentPage -= 1
            if self.currentPage == 0:
                self.previous_button.disabled = True
            self.nextButton.disabled = False
            self.updateEmbed(interaction)

        @discord.ui.button(label="Next Page", style=discord.ButtonStyle.green)
        async def next_button(self, interaction: discord.Interaction, button: discord.ui.Button):
            
            self.currentPage += 1
            if self.currentPage == len(self.pages):
                self.next_button.disabled = True
            self.previous_button.disabled = False
            self.updateEmbed(interaction)
            
        async def updateEmbed(self, interaction: discord.Interaction):

            await interaction.response.edit_message(embed = self.pageEmbeds[self.currentPage-1], view = self.pageView)
            
        self.pageView.add_item(previous_button)
        self.pageView.add_item(next_button)
        self.message = interaction.response.send_message(embed=self.pageEmbeds[0], view=self.pageView)
        

class fireDriverButton(discord.ui.Button):

    def __init__(self, driverSlot: int, team: Team, driver: Driver, bot):

        super().__init__(label = f"Fire {driver.firstName} {driver.lastName}")
        self.driverSlot = driverSlot
        self.driver = driver
        self.team = team
        self.bot = bot

    async def callback(self, interaction: discord.Interaction):

        firingEmbed = discord.Embed(
            title = "Are you sure you want to fire your driver?",
            description = "You may not be able to re-hire them later!"
        )
        await interaction.response.send_message(embed = firingEmbed, view = AreYouSure(self.fireDriver, self.dontFireDriver))

    async def fireDriver(self, interaction: discord.Interaction):

        firedEmbed = discord.Embed(
            title = f"{self.driver.firstName} {self.driver.lastName} has been fired from {self.team.name}."
        )
        await interaction.response.send_message(embed = firedEmbed)
        if self.driverSlot == 1:
            self.team.driverOne = None
        else:
            self.team.driverTwo = None
        self.bot.teamManager.updateTeam(self.team)

    async def dontFireDriver(self, interaction: discord.Interaction):

        firingCancelledEmbed = discord.Embed(
            title = "Firing Cancelled.",
            description = "Your driver is still signed!"
        )
        await interaction.response.send_message(embed = firingCancelledEmbed)
  

class manageCarButton(discord.ui.Button):

    def __init__(self, bot, team: Team):

        super().__init__(label = "Manage car")
        self.bot = bot
        self.team = team

    async def callback(self, interaction: discord.Interaction):

        return

class manageSponsorsButton(discord.ui.Button):

    def __init__(self, bot, team: Team):

        super().__init__(label = "Manage Sponsors")
        self.bot = bot
        self.team = team

    async def callback(self, interaction: discord.Interaction):

        return

class manageTeamButton(discord.ui.Button):

    def __init__(self, bot, team: Team):

        super().__init__(label = "Manage Team")
        self.bot = bot
        self.team = team

    async def callback(self, interaction: discord.Interaction):

        return


async def setup(bot: MyBot):  
    logging.info("Loading MyTeam cog...")
    await bot.add_cog(MyTeam(bot))