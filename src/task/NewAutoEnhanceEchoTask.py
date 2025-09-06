from qfluentwidgets import FluentIcon

from ok import Logger
from src.task.BaseWWTask import BaseWWTask
from src.task.WWOneTimeTask import WWOneTimeTask

# Import the new modules
from src.task.enhance_echo.scanner import EchoScanner
from src.task.enhance_echo.parser import EchoParser
from src.task.enhance_echo.evaluator import EchoEvaluator
from src.task.enhance_echo.controller import EchoController

logger = Logger.get_logger(__name__)


class NewAutoEnhanceEchoTask(WWOneTimeTask, BaseWWTask):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.name = "New Auto Enhance Echo"
        self.description = "A new, fully automated task to scan, evaluate, and upgrade echoes based on user-defined rules."
        self.icon = FluentIcon.GEM

        # Initialize the core components
        self.scanner = None
        self.parser = None
        self.evaluator = None
        self.controller = None

        # Default config will be added in a later step
        self.default_config.update({
            '_enabled': True,
        })

    def run(self):
        self.log_info("Starting the new auto enhance echo task...")

        # 1. Initialize components
        self.scanner = EchoScanner(self)
        self.parser = EchoParser(self)
        self.evaluator = EchoEvaluator(self)
        self.controller = EchoController(self)

        # 2. Load config
        config = self.get_config()
        active_preset_name = config.get('active_preset')
        presets = config.get('presets', {})
        
        if not active_preset_name or active_preset_name not in presets:
            self.log_error(f"Active preset '{active_preset_name}' not found in config. Aborting.")
            self.finished.emit()
            return
            
        active_preset = presets[active_preset_name]
        self.log_info(f"Using preset: {active_preset_name}")

        # 3. Set simulation mode
        if config.get('mode') == 'simulation':
            self.controller.set_simulation_mode(True)

        # 4. Start the process
        self.controller.navigate_to_echo_backpack()
        
        # Note: The scanner and controller are not fully integrated yet.
        # The scanner currently does its own scrolling.
        # This will be refactored later for a cleaner loop.
        
        echo_screenshots = self.scanner.scan()
        
        for i, screenshot in enumerate(echo_screenshots):
            self.log_info(f"Processing echo #{i+1}...")
            echo_data = self.parser.parse(screenshot)
            if echo_data:
                decision = self.evaluator.evaluate(echo_data, active_preset)
                # The controller's execute() method currently handles the 'SKIP'
                # action by selecting the next echo, which is redundant with
                # the scanner's loop. This is a known issue to be fixed.
                self.controller.execute(decision)
            else:
                self.log_warning("Skipping echo due to parsing failure.")

        self.log_info("Task finished.")

        # Must call this to signify the task is finished
        self.finished.emit()
