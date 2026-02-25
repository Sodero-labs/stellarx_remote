import json
from typing import Optional, List, Dict, Any

from stxlib.helper.logger import Logger
from stxlib.networkapi.rpc.client.jsonrpc.socket import ClientJSONRPCoverTCP


class StellarXControlClient(ClientJSONRPCoverTCP):
    """
    Core class for handling StellarX remote connections via JSON-RPC over TCP.
    Dynamically creates methods based on available commands
    """

    def __init__(
        self,
        *,
        name: str,
        ip: str,
        port: int,
        logger: Optional[Logger] = None,
        category: str,
        manufacturer: str,
        product: str,
        model: str,
        params: Dict[str, Any],
    ):
        super().__init__(
            name=name,
            logger=logger,
            ip=ip,
            port=port,
        )

        # Initialize instance
        self._instance_id = self._create_instance(
            name=name,
            category=category,
            manufacturer=manufacturer,
            product=product,
            model=model,
            params=params,
        )

        if not self._instance_id:
            raise ValueError(f"Failed to create terminal instance for {name}")

        # Retrieve available commands
        available_command_list = self._request_available_commands(instance_id=self._instance_id)

        if not available_command_list:
            raise ValueError(f"Failed to retrieve command list for {name}")

        # Dynamically bind methods
        for command in available_command_list:
            method = self._create_method(command)
            setattr(self, command, method)

    @property
    def middleware_type(self) -> str:
        return 'TERMINAL'

    def _create_instance(
        self,
        *,
        name: str,
        category: str,
        manufacturer: str,
        product: str,
        model: str,
        params: Dict[str, Any],
    ) -> Optional[str]:
        """Request creation of a control handler instance on the remote server."""
        try:
            response_json = self.call(
                method_name='create_control_handler',
                name=name,
                category=category,
                manufacturer=manufacturer,
                product=product,
                model=model,
                params=params
            )

            if not response_json:
                return None

            response = json.loads(response_json)

            if 'error' in response:
                if self._logger:
                    self._logger.error(self.name, f"Error creating instance: {response['error']}")
                return None
            
            if 'result' in response:
                result = response['result']
                # Assuming result format is [success_bool, instance_id] based on original code usage
                if isinstance(result, list) and len(result) > 1:
                    self.terminal_instance_id = result[1]
                    return result[1]
                
            return None

        except (json.JSONDecodeError, KeyError, IndexError) as e:
            if self._logger:
                self._logger.error(self.name, f"Exception in _create_instance: {e}")
            return None

    def _request_command(
        self,
        instance_id: str,
        command: str,
        params: Dict[str, Any]
    ) -> bool:
        """Send a command request to the specific instance."""
        try:
            response_json = self.call(
                method_name='request_command',
                instance_id=instance_id,
                command=command,
                params=params
            )

            if not response_json:
                return False

            response = json.loads(response_json)

            if 'error' in response:
                if self._logger:
                    self._logger.error(self.name, f"Command Error ({command}): {response['error']}")
                return False
            
            if 'result' in response:
                return response['result']
            
            return False

        except json.JSONDecodeError as e:
            if self._logger:
                self._logger.error(self.name, f"JSON Decode Error in _request_command: {e}")
            return False

    def _request_available_commands(
        self,
        instance_id: str
    ) -> List[str]:
        """Fetch the list of supported commands from the instance."""
        try:
            response_json = self.call(
                method_name='get_available_commands',
                instance_id=instance_id
            )

            if not response_json:
                return []

            response = json.loads(response_json)

            if 'error' in response:
                if self._logger:
                    self._logger.error(self.name, f"Error getting commands: {response['error']}")
                return []
            
            if 'result' in response:
                # The result contains [status, list_of_commands] based on usage in init
                result_data = response['result']
                if isinstance(result_data, list) and len(result_data) > 1:
                    return result_data[1]
                # Fallback if result is just the list directly
                return result_data if isinstance(result_data, list) else []

            return []

        except json.JSONDecodeError:
            return []

    def _create_method(self, method_name: str):
        """Factory method to create dynamic methods for RPC commands."""
        def generic_method(**kwargs):
            return self._request_command(
                instance_id=self._instance_id,
                command=method_name,
                params=kwargs
            )
        generic_method.__name__ = method_name
        return generic_method