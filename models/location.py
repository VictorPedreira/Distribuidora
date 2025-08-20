
class Location:
    """
    Represents a location in the logistics network.
    
    A location can be a warehouse, distribution center, or any point where
    loading/unloading operations can occur. Each location has specific
    time parameters for loading and unloading operations.
    
    Attributes:
        location_id (str): Unique identifier for the location
        base_load (int): Base time required for loading operations
        gamma (int): Time multiplier for loading based on units
        base_unload (int): Base time required for unloading operations
        delta (int): Time multiplier for unloading based on units
        load_queue (list): Queue of orders waiting to be loaded
        unload_queue (list): Queue of orders waiting to be unloaded
    """
    
    def __init__(self, location_id, base_load, gamma, base_unload, delta):
        """
        Initialize a new Location instance.
        
        Args:
            location_id (str): Unique identifier for the location
            base_load (int): Base time required for loading operations
            gamma (int): Time multiplier for loading based on units
            base_unload (int): Base time required for unloading operations
            delta (int): Time multiplier for unloading based on units
        """
        # Aqui ele está definindo os atributos do Location, que são o ID da localização, o tempo base de carga e descarga, o delta e o gamma.
        # Além disso, temos a definição de duas filas, uma para carga e outra para descarga, que são utilizadas para gerenciar os pedidos que estão na fila de processamento.
        # Esses atributos são utilizados para calcular o tempo total de carga e descarga dos pedidos na localização, juntamente com os multiplicadores gamma e delta.
        self.location_id = location_id
        self.base_load = base_load
        self.gamma = gamma
        self.base_unload = base_unload
        self.delta = delta
        self.load_queue = []  # Fila de carga (LOAD)
        self.unload_queue = []  # Fila de descarga (UNLOAD)

    def load_time(self, units):
        """
        Calculate the total time required to load a specific number of units.
        
        Args:
            units (int): Number of units to be loaded
            
        Returns:
            int: Total loading time (base_load + gamma * units)
        """
        # Aqui temos o calculo do tempo total de carga, que é o tempo base de carga padrão + o multiplicador gamma que é para a carga * a quantidade de unidades.
        # Esse método é utilizado para calcular o tempo total de carga dos pedidos na fila de carga.
        return self.base_load + self.gamma * units

    def unload_time(self, units):
        """
        Calculate the total time required to unload a specific number of units.
        
        Args:
            units (int): Number of units to be unloaded
            
        Returns:
            int: Total unloading time (base_unload + delta * units)
        """
        # Aqui temos o calculo do tempo total de descarga, que é o tempo base de descarga padrão + o multiplicador delta que é para a descarga * a quantidade de unidades.
        # Esse método é utilizado para calcular o tempo total de descarga dos pedidos na fila de descarga.
        return self.base_unload + self.delta * units
