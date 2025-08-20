class Vehicle:
    """
    Represents a vehicle in the logistics fleet.
    
    A vehicle can transport orders between locations and has a limited capacity.
    Each vehicle tracks its current location, load, and availability status.
    
    Attributes:
        vehicle_id (str): Unique identifier for the vehicle
        capacity (int): Maximum number of orders the vehicle can carry
        current_location (str): Current location identifier
        load (list): List of orders currently loaded on the vehicle
        available_at (int): Time when the vehicle will be available for next task
    """
    
    def __init__(self, vehicle_id, capacity, start_location):
        """
        Initialize a new Vehicle instance.
        
        Args:
            vehicle_id (str): Unique identifier for the vehicle
            capacity (int): Maximum number of orders the vehicle can carry
            start_location (str): Initial location identifier
        """
        # Aqui ele define os atributos do veículo, que são o ID do veículo, a capacidade máximo de carga do veículo, a localização atual de onde o veículo irá sair,
        # a carga atual do veículo que é a lista de pedidos que o veículo está transportando e o tempo em que o veículo estará disponível para a próxima tarefa.
        self.vehicle_id = vehicle_id
        self.capacity = capacity
        self.current_location = start_location
        self.load = []
        self.available_at = 0
    
    def __str__(self):
        """
        String representation of the vehicle.
        
        Returns:
            str: String describing the vehicle and its current location
        """
        # Retorna uma string que representa o veículo, incluindo informações como seu Id e a localização atual.
        # Isso é útil para visualizar o estado do veículo na simulação e nos testes.
        return f"Vehicle {self.vehicle_id} at {self.current_location}"

    def unload(self, location):
        """
        Unload orders at a specific location.
        
        Simulates unloading orders that have the specified location as their destination.
        Orders are removed from the vehicle's load when unloaded.
        
        Args:
            location: Location object where unloading occurs
            
        Returns:
            list: List of orders that were unloaded
        """
        # Aqui é o sistema de descarga dos pedido, então ele analisa se a localização atual do veiculo condiz com a localização de destino do pedido.
        # Caso seja True, o pedido é removido da carga do veículo e adicionado a lista de pedidos descarregados como uma forma de gerenciar.
        unloaded = []
        for order in self.load:
            if order.destination == location.location_id:
                unloaded.append(order)
                self.load.remove(order)
        return unloaded
    
    def load_order(self, order):
        """
        Load an order onto the vehicle.
        
        Attempts to load an order if the vehicle has available capacity.
        
        Args:
            order: Order object to be loaded
            
        Returns:
            bool: True if order was loaded successfully, False otherwise
        """
        # Aqui ele identifica se o veiculo tem capacidade suficiente para carregar o pedido.
        # Se sim, o pedido é adicionado a carga do veículo e retorna True, caso contrário retorna False.
        if order.units <= self.capacity - sum(o.units for o in self.load):
            if len(self.load) < self.capacity:
                self.load.append(order)
                return True
        return False
