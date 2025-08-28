import random

class Policy:
    """
    Base policy class for vehicle routing decisions.
    
    A policy defines how vehicles make decisions about loading, unloading,
    and routing in the logistics network. This is a base implementation
    that can be extended with more sophisticated optimization algorithms.
    
    Attributes:
        locations (dict): Dictionary of available locations
        fleet (list): List of available vehicles
    """
    
    def __init__(self, locations, fleet, arcs, orders, from_location, to_location, transit_time):
        """
        Initialize a new Policy instance.
        
        Args:
            locations (dict): Dictionary of available locations
            fleet (list): List of available vehicles
        """
        # Aqui ele puxa o dicionario de localizações disponiveis e a frota de veículos disponíveis.
        # Esses atributos são utilizados para gerenciar as decisões de roteamento dos veículos na simulação.
        self.locations = locations
        self.fleet = fleet
        self.arcs = arcs
        self.orders = orders
        self.from_location = from_location
        self.to_location = to_location
        self.transit_time = transit_time


    def calculo_trajeto(self, from_location, to_location, transit_time):
        trajeto = {}
        for i in range(len(from_location)):
            trajeto[(from_location[i], to_location[i])] = transit_time[i]
        print(trajeto)
        return trajeto
        
      

    # def choose_actions(self, vehicle, now):
    #     """
    #     Choose actions for a vehicle at a given time.
        
    #     This method determines what actions a vehicle should take,
    #     including unloading orders, loading new orders, and selecting
    #     the next location to visit.
        
    #     Args:
    #         vehicle: Vehicle object to make decisions for
    #         now (int): Current simulation time
            
    #     Returns:
    #         tuple: (unloads, loads, next_location) where:
    #             - unloads: list of orders to unload
    #             - loads: list of orders to load
    #             - next_location: next location to visit
    #     """
    #     # Aqui temos a lógica de decisão do veiculo, onde ele ira descarregar pedidos, carregar novos pedidos e selecionar a próxima localização.
    #     # Inicializa as listas de pedidos a serem descarregados e carregados, e define a próxima localização como a localização atual do veículo.
    #     # Essas listas são utilizadas para gerenciar os pedidos que o veículo irá processar na simulação.
    #     time_to_next_location = []
    #     unloads = []
    #     loads = []
    #     next_location = vehicle.current_location
    #     # Descarrega pedidos na localização atual do veículo
    #     # Aqui ele chama o método unload do veículo, que irá descarregar os pedidos na localização atual.
    #     # O método unload retorna uma lista de pedidos que foram descarregados com sucesso.
    #     unloads = vehicle.unload(self.locations[vehicle.current_location])
    #     # Carrega novos pedidos na localização atual do veículo
    #     for from_location, to_location, transit_time in self.arcs:
    #         time_to_next_location.append(from_location, to_location, transit_time)

 
    #     print(time_to_next_location)
            
        
        
    #     # Aqui ele itera sobre a fila de carga da localização atual do veículo e tenta carregar os pedidos.
    #     for order in self.locations[vehicle.current_location].load_queue:
    #         if vehicle.load_order(order):
    #             loads.append(order)
    #     # Atualiza a localização atual do veículo
    #     next_location = self.get_next_location(vehicle.current_location)
    #     # Atualiza a localização do veículo para a próxima localização
    #     return unloads, loads, next_location

    # def get_next_location(self, current_location):
    #     """
    #     Determine the next location for a vehicle to visit.
        
    #     This method implements the routing logic to decide which location
    #     a vehicle should visit next. Currently uses a simple random selection
    #     but can be enhanced with optimization algorithms.
        
    #     Args:
    #         current_location (str): Current location identifier
            
    #     Returns:
    #         str: Next location identifier to visit
    #     """
    #     # Aqui o codigo escolhe aleatoriamente a próxima localização para o veículo visitar.
    #     return random.choice(list(self.locations.keys()))
    
# class MinhaPolicy(Policy):
#     def choose_actions(self, vehicle, now, **args):
#         unloads = []
#         loads = []
#         unloads = vehicle.unload(self.locations[vehicle.current_location])
#         next_location = vehicle.current_location
#         for order in self.locations[vehicle.current_location].load_queue:
#             if vehicle.load_order(order):
#                 loads.append(order)
#         # Aqui ele escolhe a próxima localização com base no tempo de trânsito do arco.
#         # Isso pode ser melhorado com uma lógica mais complexa que considere o tempo de trânsito e a carga atual do veículo.
#         transit_time = self.locations[vehicle.current_location].load_time(len(loads))
#         # Aqui ele poderia implementar uma lógica mais complexa para escolher a próxima localização com base no tempo de trânsito e na carga atual do veículo.
#         # Por exemplo, ele poderia calcular o tempo total de trânsito para cada localização e escolher a que tem o menor tempo total.
#         # next_location = self.get_next_location(vehicle.current_location)
#         # Aqui ele poderia implementar uma lógica mais complexa para escolher a próxima localização com base no tempo de trânsito e na carga atual do veículo.
#         time_to_next_location = self.locations[vehicle.current_location].unload_time(len(unloads))
#         total_time = transit_time + time_to_next_location
#         orders=[]
#         orders.append(total_time)
#         if self.locations.arch_exists(vehicle.current_location, next_location):
#             # Aqui ele verifica se existe um arco entre a localização atual do veículo e a próxima localização.
#             # Se existir, ele retorna a próxima localização.
#             return unloads, loads, next_location
#         else:   
#              return unloads, loads, vehicle.current_location
#         # Se não existir um arco, ele retorna a localização atual do veículo.
       

#         return super().choose_actions(vehicle, now, **args)
#         # Aqui ele chama o método choose_actions da classe Policy, que irá escolher as ações para o veículo com base na política definida.
#         # Isso permite que a MinhaPolicy utilize a lógica de decisão da Policy, mas com a possibilidade de adicionar lógica adicional específica para a MinhaPolicy.
#     def get_next_location(self, current_location):
        
#         return super().get_next_location(current_location)
        
