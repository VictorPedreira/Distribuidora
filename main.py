"""
Main module for the logistics routing simulation system.

This module demonstrates the usage of the simulation framework by loading
sample data from JSON and running simulations with different routing policies.
"""

import json
from models.location import Location
from models.order import Order
from models.vehicle import Vehicle
from models.arc import Arc
from models.policy import Policy
from simulator.simulator import Simulator

def load_simulation_data(json_file_path):
    """
    Load simulation data from JSON file.
    
    Args:
        json_file_path (str): Path to the JSON file containing simulation data
        
    Returns:
        tuple: (locations, arcs, orders, fleet)
    """
    # Está abrindo o arquivo JSON e carregando os dados para dentro de estruturas em listas de cada dado separado.
    with open(json_file_path, 'r') as file:
        data = json.load(file)
    
    # Create Location instances
    # Aqui ele está crianado uma lista de objetos Location, que são as localizações.
    # que serão utilizadas na simulação. e colocando todos os dados dentro de um dicionário chamado locations.
    # Cada localização contém informações sobre capacidade de carga da base, tempo de carga e descarga 
    locations = {}
    for loc_id, loc_data in data['locations'].items():
        locations[loc_id] = Location(
            location_id=loc_data['location_id'],
            base_load=loc_data['base_load'],
            gamma=loc_data['gamma'],
            base_unload=loc_data['base_unload'],
            delta=loc_data['delta']
        )
    
    # Create Arc instances
    # Aqui ele está criando uma lista de objetos Arc, que são as conexões entre as localizações.
    # Cada Arc contém informações sobre de onde para onde ele vai, e o tempo de trânsito.
    arcs = []
    for arc_data in data['arcs']:
        arcs.append(Arc(
            from_location=arc_data['from_location'],
            to_location=arc_data['to_location'],
            transit_time=arc_data['transit_time']
        ))
    
    # Create Order instances
    # Aqui ele está criando uma lista de objetos Order, que são os pedidos que serão processados pela simulação.
    # Onde cada pedido contém informações sobre o ID do pedido, origem, destino, tempo de liberação, tempo de vencimento e unidades.
    orders = []
    for order_data in data['orders']:
        orders.append(Order(
            order_id=order_data['order_id'],
            origin=order_data['origin'],
            destination=order_data['destination'],
            release_time=order_data['release_time'],
            due_time=order_data['due_time'],
            units=order_data['units']
        ))
    
    # Create Vehicle instances
    # Aqui ele está criando uma lista de objetos Vehicle, que são os veículos que são ultilizados na simulação pela empresa.
    # Cada veículo contém informações sobre o ID do veículo, capacidade carga e localização inicial.
    fleet = []
    for vehicle_data in data['fleet']:
        fleet.append(Vehicle(
            vehicle_id=vehicle_data['vehicle_id'],
            capacity=vehicle_data['capacity'],
            start_location=vehicle_data['start_location']
        ))
    # Aqui ele está retornando para a função as listas preenchidas com os dados do JSON.    
    # sendo locations, arcs, orders e fleet(Vehicle).
    return locations, arcs, orders, fleet

def main():
    """
    Main function that demonstrates the simulation system.
    
    Loads logistics data from JSON file including locations, orders, vehicles,
    and network connections, then runs a simulation to demonstrate
    the system's capabilities.
    """
    # Load simulation data from JSON
    # Aqui ele está definindo o caminho do arquivo JSON que contém os dados da simulação e chamando a função load_simulation_data.
    json_file_path = "D:\Projeto_bootcamp\desafio-de-otimiza-o-VictorPedreira\simulation_inputs.json"
    # Aqui começa um bloco try-except para tratar possíveis erros ao carregar os dados do JSON. 
    # Onde ele tenta carregar os dados do arquivo JSON e, caso ocorra algum erro, ele exibe uma mensagem de erro referente a cada problema.
    try:
        locations, arcs, orders, fleet = load_simulation_data(json_file_path)
        print(f"Dados carregados com sucesso do arquivo: {json_file_path}")
    except FileNotFoundError:
        print(f"Erro: Arquivo {json_file_path} não encontrado!")
        return
    except json.JSONDecodeError:
        print(f"Erro: Arquivo {json_file_path} não é um JSON válido!")
        return
    except Exception as e:
        print(f"Erro ao carregar dados: {e}")
        return
    # Aqui ele está criando uma instância da classe Policy, que é responsável por definir a política de roteamento.
    # Ele passa as localizações e a frota de veículos para a política.
    policy = Policy(locations, fleet)
    # Aqui ele está criando uma instância da classe Simulator, que é responsável por executar a simulação.
    # E ele passa todos os dados carregados para que a simulação possa ser executada corretamente.
    simulator = Simulator(locations, arcs, orders, fleet)
    # Aqui ele está executando a simulação.
    results = simulator.run(policy)
    # Aqui ele está exibindo os resultados da simulação.
    print("Resultados da Simulação:")
    print(results)


if __name__ == "__main__":
    main()
