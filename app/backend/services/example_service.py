"""
Example service module.
Place your business logic here, separate from routes and models.
"""


class ExampleService:
    """Example service class."""
    
    @staticmethod
    def get_example_data():
        """Example service method."""
        return {
            'message': 'This is example data from a service',
            'timestamp': '2024-01-01T00:00:00Z'
        }

