from app.commands.common import CommandBase
from app.commands.dm_commands import commands


class DmCommandHandler:
    def __init__(self):
        self.commands = {}
        self._register_commands()

    async def execute(self, message):
        command = message.content.split()
        if len(command) == 0:
            return
        command_name = command[0]
        CommandToExecute = self.commands.get(command_name)
        if not CommandToExecute:
            raise ValueError(f"Command not found: {command_name}")
        command = CommandToExecute()
        await command.execute(message)

    def _register_commands(self):
        for attr_name in dir(commands):
            attr = getattr(commands, attr_name)
            if isinstance(attr, type) and attr is not CommandBase:
                if attr.name in self.commands:
                    raise ValueError(f"Duplicate command name: {attr.name}")
                self.commands[attr.name] = attr
