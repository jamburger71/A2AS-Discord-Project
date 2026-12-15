import discord
from discord import app_commands
from discord.ext import commands
import logging

from Classes.myBot import MyBot
from Classes.driver import Driver
from areyousure import AreYouSure
import helpers


class AdminManageDrivers(commands.Cog):

    def __init__(self, bot: MyBot):
        self.bot = bot

    async def cog_load(self):
        logging.info("AdminManageDrivers cog loaded successfully.")

    @app_commands.command(name="adminmanagedrivers")
    @app_commands.checks.has_role("Moderator")
    async def adminmanagedrivers(self, interaction: discord.Interaction):

        await mainMenu(self.bot, interaction)


async def mainMenu(bot, interaction: discord.Interaction):

    DriverManageEmbed = discord.Embed(
        title="Manage Drivers",
        description="For Admins Only - manage the whole driver database here."
    )

    DriverManageView = discord.ui.View(timeout=60)
    DriverManageView.add_item(addDriverButton(bot))
    DriverManageView.add_item(addRandomDriversButton(bot))
    DriverManageView.add_item(editDriverButton(bot))
    DriverManageView.add_item(ageAllDriversButton(bot))
    DriverManageView.add_item(deleteAllDriversButton(bot))

    await interaction.response.send_message(embed=DriverManageEmbed, view=DriverManageView)


class addDriverButton(discord.ui.Button):

    def __init__(self, bot):

        super().__init__(label="Add Driver")
        self.bot = bot

    async def callback(self, interaction: discord.Interaction):

        await interaction.response.send_modal(addDriverModal(self.bot))


class addDriverModal(discord.ui.Modal, title="Add New Driver"):

    def __init__(self, bot):

        super().__init__()
        self.bot = bot

    name = discord.ui.TextInput(label="Firstname/Surname/Age/Nationality", placeholder="Use / to separate values")
    paceStats = discord.ui.TextInput(label="Quali pace/Race pace/Wet pace", placeholder="Between 0 & 100")
    racecraftStats = discord.ui.TextInput(label="Tyre Management/Aggressiveness/Defending", placeholder="Between 0 & 100")
    cost = discord.ui.TextInput(label="Season cost", placeholder="Can be negative - pay driver!")

    async def on_submit(self, interaction: discord.Interaction):

        await interaction.response.defer()

        driverDetails = tuple(self.name.value.split('/'))
        driverPace = tuple(self.paceStats.value.split('/'))
        driverRacecraft = tuple(self.racecraftStats.value.split('/'))
        driverCost = tuple(self.cost.value,)
        if len(driverDetails) == 4 and len(driverPace) == 3 and len(driverRacecraft) == 3:
            driverID = self.bot.keyValManager.getAndIterateKeyVal("NextDriverID")
            self.bot.driverManager.insertDriver(Driver((driverID, True) + driverDetails + driverPace + driverRacecraft + driverCost))

        addedDriverEmbed = discord.Embed(
            title=f"Added {driverDetails[0]} {driverDetails[1]} to database.",
            description="Use the buttons below to choose another action."
        )
        addedDriverView = discord.ui.View(timeout=300)
        addedDriverView.add_item(returnToMenuButton(self.bot))
        addedDriverView.add_item(addDriverButton(self.bot))

        await interaction.followup.send(embed=addedDriverEmbed, view=addedDriverView)


class returnToMenuButton(discord.ui.Button):

    def __init__(self, bot):

        super().__init__(label="Return to Menu")
        self.bot = bot

    async def callback(self, interaction: discord.Interaction):

        await mainMenu(self.bot, interaction)


class returnToDriverButton(discord.ui.Button):

    def __init__(self, bot: MyBot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(label="Return to Edit Driver")

    async def callback(self, interaction: discord.Interaction):

        await editDriverMenu(interaction, self.bot, self.driver)


class addRandomDriversButton(discord.ui.Button):

    def __init__(self, bot):

        super().__init__(label="Add Random Drivers")
        self.bot = bot

    async def callback(self, interaction: discord.Interaction):

        await interaction.response.send_modal(addRandomDriversModal(self.bot))


class addRandomDriversModal(discord.ui.Modal, title="Driver Randomizer"):

    def __init__(self, bot: MyBot):

        super().__init__(timeout=60)
        self.bot = bot

    howMany = discord.ui.TextInput(
        label="How many drivers?",
        placeholder="1 to 100"
    )

    async def on_submit(self, interaction: discord.Interaction):

        await interaction.response.send_message("Adding random drivers. Please be patient...")
        driverCount = self.howMany.value
        newDrivers = []
        for _ in range(int(driverCount)):
            driverID = self.bot.keyValManager.getAndIterateKeyVal("NextDriverID")
            newDriver = Driver.randomDriver(driverID=driverID)
            newDrivers.append(newDriver)
            self.bot.driverManager.insertDriver(newDriver)
        description = "```ID   NAME                 QPA RPA WPA TYR AGG DEF COST"
        for driver in newDrivers:
            description += f"\n{helpers.scaleText(driver.ID, 4)} "
            description += helpers.scaleText(driver.firstName + " " + driver.lastName, 20) + " "
            description += helpers.scaleText(driver.qualiPace, 4) + helpers.scaleText(driver.racePace, 4)
            description += helpers.scaleText(driver.wetPace, 4) + helpers.scaleText(driver.tyreManagement, 4)
            description += helpers.scaleText(driver.aggressiveness, 4) + helpers.scaleText(driver.defending, 4)
            description += str(driver.contractCost)
        addedDriversEmbed = discord.Embed(
            title=f"Added {driverCount} drivers to the database:",
            description=description + "```"
        )
        addedDriversView = discord.ui.View()
        addedDriversView.add_item(returnToMenuButton(self.bot))
        await interaction.followup.send(embed=addedDriversEmbed, view=addedDriversView)


async def editDriverMenu(interaction: discord.Interaction, bot: MyBot, driver: Driver):

    editDriverEmbed = discord.Embed(
        title=f"Edit {driver.firstName} {driver.lastName} (ID: {driver.ID})",
        description=f"""Details:
        ID: {driver.ID}
        First Name: {driver.firstName}
        Last Name: {driver.lastName}
        Nationality: {driver.nationality}
        Age: {driver.age}
        Active: {driver.isActive}
        Qualifying Pace: {driver.qualiPace}
        Race Pace: {driver.racePace}
        Wet Pace: {driver.wetPace}
        Tyre Management: {driver.tyreManagement}
        Aggressiveness: {driver.aggressiveness}
        Defending: {driver.defending}
        Contract Cost: {driver.contractCost}"""
    )
    editDriverView = discord.ui.View()
    editDriverView.add_item(editDriverNameButton(bot, driver))
    editDriverView.add_item(editDriverPaceButton(bot, driver))
    editDriverView.add_item(editDriverStyleButton(bot, driver))
    editDriverView.add_item(editDriverContractButton(bot, driver))
    editDriverView.add_item(deleteDriverButton(bot, driver))
    await interaction.response.send_message(embed=editDriverEmbed, view=editDriverView)


class editDriverModal(discord.ui.Modal):

    def __init__(self, bot: MyBot):

        self.bot = bot
        super().__init__(title="Select Driver to Edit")
        self.driverIDInput = discord.ui.TextInput(
            label="Driver ID",
            placeholder="..."
        )
        self.add_item(self.driverIDInput)

    async def on_submit(self, interaction: discord.Interaction):

        driverID = self.driverIDInput.value
        driver = self.bot.driverManager.getDriver(driverID)
        if driver is not None:
            await editDriverMenu(interaction, self.bot, driver)
        else:
            failedEmbed = discord.Embed(
                title=f"Failed to find Driver with ID {driverID}",
                description="The driver does not exist in the database. Please try again."
            )
            failedView = discord.ui.View()
            failedView.add_item(retryEditDriverModalButton(self.bot))
            failedView.add_item(returnToMenuButton(self.bot))
            await interaction.response.send_message(embed=failedEmbed, view=failedView)


class retryEditDriverModalButton(discord.ui.Button):

    def __init__(self, bot: MyBot):

        super().__init__(label="Retry")
        self.bot = bot

    async def callback(self, interaction: discord.Interaction):

        await interaction.response.send_modal(editDriverModal(self.bot))


class editDriverButton(discord.ui.Button):

    def __init__(self, bot):

        super().__init__(label="Edit Driver")
        self.bot = bot

    async def callback(self, interaction: discord.Interaction):

        await interaction.response.send_modal(editDriverModal(self.bot))


class editDriverNameButton(discord.ui.Button):

    def __init__(self, bot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(label="Edit Name/Nationality/Age")

    async def callback(self, interaction: discord.Interaction):

        await interaction.response.send_modal(editDriverNameModal(self.bot, self.driver))


class editDriverNameModal(discord.ui.Modal):

    def __init__(self, bot: MyBot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(title=f"Edit {driver.firstName} {driver.lastName} (ID: {driver.ID})")
        self.firstName = discord.ui.TextInput(
            label="First Name (Leave blank if not changing)",
            placeholder=driver.firstName,
            required=False
        )
        self.lastName = discord.ui.TextInput(
            label="Last Name (leave blank if not changing)",
            placeholder=driver.lastName,
            required=False
        )
        self.nationality = discord.ui.TextInput(
            label="Nationality (leave blank if not changing)",
            placeholder=driver.nationality,
            required=False
        )
        self.age = discord.ui.TextInput(
            label="Age (leave blank if not changing)",
            placeholder=driver.age,
            required=False
        )
        self.add_item(self.firstName)
        self.add_item(self.lastName)
        self.add_item(self.nationality)
        self.add_item(self.age)

    async def on_submit(self, interaction: discord.Interaction):

        description = "Changes:"
        if self.firstName.value != "" and self.firstName.value != self.driver.firstName:
            description += f"\n{self.firstName.value} -> {self.firstName.value}"
            self.driver.firstName = self.firstName.value
        if self.lastName.value != "" and self.lastName.value != self.driver.lastName:
            description += f"\n{self.lastName.value} -> {self.lastName.value}"
            self.driver.lastName = self.lastName.value
        if self.nationality.value != "" and self.nationality.value != self.driver.nationality:
            description += f"\n{self.driver.nationality} -> {self.nationality.value}"
            self.driver.nationality = self.nationality.value
        if self.age.value != "" and int(self.age.value) != self.driver.age:
            description += f"\n{self.driver.age} -> {self.age.value}"
            self.driver.age = int(self.age.value)
        if description == "Changes:":
            description += "\nNo changes made."
        self.bot.driverManager.updateDriver(self.driver)
        editedDriverEmbed = discord.Embed(
            title=f"Updated driver with ID {self.driver.ID}",
            description=description
        )
        editedDriverView = discord.ui.View()
        editedDriverView.add_item(returnToMenuButton(self.bot))
        editedDriverView.add_item(returnToDriverButton(self.bot, self.driver))
        await interaction.response.send_message(embed=editedDriverEmbed, view=editedDriverView)


class editDriverPaceButton(discord.ui.Button):

    def __init__(self, bot: MyBot, driver: Driver):

        super().__init__(label="Edit Pace")
        self.bot = bot
        self.driver = driver

    async def callback(self, interaction: discord.Interaction):

        await interaction.response.send_modal(editDriverPaceModal(self.bot, self.driver))


class editDriverPaceModal(discord.ui.Modal):

    def __init__(self, bot: MyBot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(title=f"Editing {self.driver.ID}| {self.driver.firstName} {self.driver.lastName}")
        self.qualiPace = discord.ui.TextInput(
            label="Qualifying Pace",
            placeholder=driver.qualiPace,
            required=False
        )
        self.racePace = discord.ui.TextInput(
            label="Race Pace",
            placeholder=driver.qualiPace,
            required=False
        )
        self.wetPace = discord.ui.TextInput(
            label="Wet Pace",
            placeholder=driver.wetPace,
            required=False
        )
        self.add_item(self.qualiPace)
        self.add_item(self.racePace)
        self.add_item(self.wetPace)

    async def on_submit(self, interaction: discord.Interaction):

        description = "Changes:"
        if self.qualiPace.value != "" and int(self.qualiPace.value) != self.driver.qualiPace:
            description += f"\nQualifying Pace: {self.driver.qualiPace} -> {self.qualiPace.value}"
            self.driver.qualiPace = int(self.qualiPace.value)
        if self.racePace.value != "" and int(self.racePace.value) != self.driver.racePace:
            description += f"\nRace Pace: {self.driver.racePace} -> {self.racePace.value}"
            self.driver.racePace = int(self.racePace.value)
        if self.wetPace.value != "" and int(self.wetPace.value) != self.driver.wetPace:
            description += f"\nWet Pace: {self.driver.wetPace} -> {self.wetPace.value}"
            self.driver.wetPace = int(self.wetPace.value)

        editedDriverEmbed = discord.Embed(
            title=f"Edited {self.driver.ID}| {self.driver.firstName} {self.driver.lastName}",
            description=description
        )
        editedDriverView = discord.ui.View()
        editedDriverView.add_item(returnToMenuButton(self.bot))
        editedDriverView.add_item(returnToDriverButton(self.bot, self.driver))
        await interaction.response.send_message(embed=editedDriverEmbed, view=editedDriverView)


class editDriverStyleButton(discord.ui.Button):

    def __init__(self, bot: MyBot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(label="Edit driving style")

    async def callback(self, interaction: discord.Interaction):

        await interaction.response.send_modal(editDriverStyleModal(self.bot, self.driver))


class editDriverStyleModal(discord.ui.Modal):

    def __init__(self, bot: MyBot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(title=f"Editing {self.driver.ID} | {self.driver.fullName()}")

        self.tyreManagement = discord.ui.TextInput(
            label="Tyre Management:",
            placeholder=driver.tyreManagement,
            required=False
        )
        self.aggressiveness = discord.ui.TextInput(
            label="Aggressiveness:",
            placeholder=driver.aggressiveness,
            required=False
        )
        self.defending = discord.ui.TextInput(
            label="Defending",
            placeholder=driver.defending,
            required=False
        )
        self.add_item(self.tyreManagement)
        self.add_item(self.aggressiveness)
        self.add_item(self.defending)

    async def on_submit(self, interaction: discord.Interaction):

        description = "Changes:"
        if self.tyreManagement.value != "" and int(self.tyreManagement.value) != self.driver.tyreManagement:
            description += f"\nTyre Management: {self.driver.tyreManagement} -> {self.tyreManagement.value}"
            self.driver.tyreManagement = int(self.tyreManagement.value)
        if self.aggressiveness.value != "" and int(self.aggressiveness.value) != self.driver.aggressiveness:
            description += f"\nAggressiveness: {self.driver.aggressiveness} -> {self.aggressiveness.value}"
            self.driver.aggressiveness = int(self.aggressiveness.value)
        if self.defending.value != "" and int(self.defending.value) != self.driver.defending:
            description += f"\nDefending: {self.driver.defending} -> {self.defending.value}"
            self.driver.defending = int(self.defending.value)

        self.bot.driverManager.updateDriver(self.driver)
        editedDriverEmbed = discord.Embed(
            title=f"Edited {self.driver.ID}| {self.driver.firstName} {self.driver.lastName}",
            description=description
        )
        editedDriverView = discord.ui.View()
        editedDriverView.add_item(returnToMenuButton(self.bot))
        editedDriverView.add_item(returnToDriverButton(self.bot, self.driver))
        await interaction.response.send_message(embed=editedDriverEmbed, view=editedDriverView)


class editDriverContractButton(discord.ui.Button):

    def __init__(self, bot: MyBot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(label="Edit Contract")

    async def callback(self, interaction: discord.Interaction):

        await interaction.response.send_modal(editDriverContractModal(self.bot, self.driver))


class editDriverContractModal(discord.ui.Modal):

    def __init__(self, bot: MyBot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(title=f"Editing {self.driver.ID}| {self.driver.firstName} {self.driver.lastName}")

        self.contractCost = discord.ui.TextInput(
            label="Contract Cost",
            placeholder=driver.contractCost,
            required=False
        )
        self.add_item(self.contractCost)

    async def on_submit(self, interaction: discord.Interaction):

        editedDriverEmbed = discord.Embed(
            title=f"Edited {self.driver.ID}| {self.driver.firstName} {self.driver.lastName}",
            description=f"Contract Cost: {self.driver.contractCost} -> {self.contractCost.value}"
        )
        editedDriverView = discord.ui.View()
        editedDriverView.add_item(returnToMenuButton(self.bot))
        editedDriverView.add_item(returnToDriverButton(self.bot, self.driver))
        self.driver.contractCost = int(self.contractCost.value)
        self.bot.driverManager.updateDriver(self.driver)
        await interaction.response.send_message(embed=editedDriverEmbed, view=editedDriverView)


class retireDriverButton(discord.ui.Button):

    def __init__(self, bot: MyBot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(label="Retire/Unretire Driver")

    async def callback(self, interaction: discord.Interaction):

        self.driver.isActive = not self.driver.isActive
        self.bot.driverManager.updateDriver(self.driver)
        if self.driver.isActive:
            retiredDriverEmbed = discord.Embed(
                title=f"Unretired {self.driver.ID}| {self.driver.firstName} {self.driver.lastName}",
                description="The driver has been unretired and is now active."
            )
        else:
            retiredDriverEmbed = discord.Embed(
                title=f"Retired {self.driver.ID}| {self.driver.firstName} {self.driver.lastName}",
                description="The driver has been retired and is no longer active."
            )
        retiredDriverView = discord.ui.View()
        retiredDriverView.add_item(returnToMenuButton(self.bot))
        retiredDriverView.add_item(returnToDriverButton(self.bot, self.driver))
        await interaction.response.send_message(embed=retiredDriverEmbed, view=retiredDriverView)


class deleteAllDriversButton(discord.ui.Button):
    
    def __init__(self, bot: MyBot):

        self.bot = bot
        super().__init__(label="Delete All Drivers")
        
    async def callback(self, interaction: discord.Interaction):
        
        async def confirm(interaction: discord.Interaction):

            confirmEmbed = discord.Embed(title="All drivers deleted from database.")
            confirmView = discord.ui.View()
            confirmView.add_item(returnToMenuButton(self.bot))
            self.bot.driverManager.removeAllDrivers()
            await interaction.response.send_message(embed=confirmEmbed, view=confirmView)

        async def deny(interaction: discord.Interaction):

            denyEmbed = discord.Embed(title="Operation Cancelled.")
            denyView = discord.ui.View()
            denyView.add_item(returnToMenuButton(self.bot))
            await interaction.response.send_message(embed=denyEmbed, view=denyView)

        areYouSureEmbed = discord.Embed(
            title=f"Are you sure you want to delete all drivers from the database?",
            description="This action cannot be reversed!"
        )
        await interaction.response.send_message(
            embed=areYouSureEmbed,
            view=AreYouSure(confirm, deny)
        )


class deleteDriverButton(discord.ui.Button):

    def __init__(self, bot: MyBot, driver: Driver):

        self.bot = bot
        self.driver = driver
        super().__init__(label="Delete Driver")

    async def callback(self, interaction: discord.Interaction):

        async def confirm(interaction: discord.Interaction):

            confirmEmbed = discord.Embed(title="Driver deleted from database.")
            confirmView = discord.ui.View()
            confirmView.add_item(returnToMenuButton(self.bot))
            self.bot.driverManager.removeDriver(self.driver.ID)
            await interaction.response.send_message(embed=confirmEmbed, view=confirmView)

        async def deny(interaction: discord.Interaction):

            denyEmbed = discord.Embed(title="Operation Cancelled.")
            denyView = discord.ui.View()
            denyView.add_item(returnToMenuButton(self.bot))
            denyView.add_item(returnToDriverButton(self.bot, self.driver))
            await interaction.response.send_message(embed=denyEmbed, view=denyView)

        areYouSureEmbed = discord.Embed(
            title=f"Are you sure you want to delete {self.driver.fullName()} from the database?",
            description="This action cannot be reversed!"
        )
        await interaction.response.send_message(
            embed=areYouSureEmbed,
            view=AreYouSure(confirm, deny)
        )


class ageAllDriversButton(discord.ui.Button):

    def __init__(self, bot):

        super().__init__(label="Age Drivers +1")
        self.bot = bot

    async def callback(self, interaction: discord.Interaction):

        areYouSureEmbed = discord.Embed(
            title="Are you sure you want to age all drivers?",
            description="This action cannot be reversed."
        )

        async def confirm(interaction: discord.Interaction):
            self.bot.driverManager.ageAllDrivers()
            await interaction.response.send_message("All drivers aged by 1 year.")

        async def deny(interaction: discord.Interaction):
            await interaction.response.send_message("Command Cancelled.")

        await interaction.response.send_message(embed=areYouSureEmbed, view=AreYouSure(confirm, deny))


async def setup(bot: MyBot):
    print(f"Loading {AdminManageDrivers.__name__} cog...")
    await bot.add_cog(AdminManageDrivers(bot))
