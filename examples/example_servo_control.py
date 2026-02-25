import sys
import os
import time
import logging

# Append the parent directory to the system path to allow importing the local module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stellarx_remote import StellarXControlClient

# ==============================================================================
# Configuration & Constants
# ==============================================================================
SERVER_IP = '10.0.0.1'  # IP address of the StellarX robot
RPC_PORT = 9900
RETRY_INTERVAL = 1.0         # Seconds to wait before retrying connection

# Default parameters for the robot instance (Do not modify)
DEFAULT_ROBOT_PARAMS = {
    'debug_level': 'DEBUG',
    'safety_controller_check_enable': False,
    'motion_parameter': {
        'default_tcp_speed': 0.2,
        'default_acceleration_time': 0.5,
    },
    'ip_address': 'localhost',
    'command_server_port': 9009,
    'status_server_port': 9010
}

# ==============================================================================
# Logger Setup
# ==============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)


def create_robot_instance() -> StellarXControlClient:
    """Attempt to create and return an StellarXControlClient instance."""
    robot_name = 'stellar_robot'
    robot_model = 'custom_robot'

    while True:
        try:
            logger.info(f"Attempting to connect to robot subsystem (Name: {robot_name})...")
            
            terminal_robot = StellarXControlClient(
                name=robot_name,
                ip=SERVER_IP,
                port=RPC_PORT,
                category='manipulator',
                manufacturer='SODERO',
                product='custom_robot',
                model=robot_model,
                params=DEFAULT_ROBOT_PARAMS
            )
            
            logger.info("Successfully created robot subsystem instance.")
            return terminal_robot

        except ValueError as e:
            logger.warning(f"Connection failed: {e}. Retrying in {RETRY_INTERVAL}s...")
            time.sleep(RETRY_INTERVAL)
        except Exception as e:
            logger.error(f"Unexpected error during connection: {e}")
            time.sleep(RETRY_INTERVAL)


def main() -> None:
    """Main execution loop for controlling the robot."""
    # Initialize and connect to the robot instance (Blocks until successful)
    robot = create_robot_instance()

    while True:
        # Call dynamically generated RPC methods
        robot.set_servo_on_off(state=True)
        logger.info("Servo turned ON")
        time.sleep(1)
        
        robot.set_servo_on_off(state=False)
        logger.info("Servo turned OFF")
        time.sleep(1)

if __name__ == "__main__":
    main()