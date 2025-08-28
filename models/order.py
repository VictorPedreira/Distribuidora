
class Order:
    """
    Represents a logistics order to be transported between locations.
    
    An order defines a transportation request with origin, destination,
    timing constraints, and cargo specifications.
    
    Attributes:
        order_id (str): Unique identifier for the order
        origin (str): Origin location identifier
        destination (str): Destination location identifier
        release_time (int): Time when the order becomes available for pickup
        due_time (int): Deadline for order delivery
        units (int): Number of units/cargo to be transported
        delivery_time (int): Actual time when the order was delivered
    """
    
    def __init__(self, order_id, origin, destination, release_time, due_time, units):
        """
        Initialize a new Order instance.
        
        Args:
            order_id (str): Unique identifier for the order
            origin (str): Origin location identifier
            destination (str): Destination location identifier
            release_time (int): Time when the order becomes available for pickup
            due_time (int): Deadline for order delivery
            units (int): Number of units/cargo to be transported
        """
        # Nessa parte pegamos os dados do pedido e iniciamos os atributos do order, que são o ID do pedido, 
        # a origem, o destino, o tempo de liberação, o tempo do vencimenta, a quantidade de unidades e o tempo para a entrega
        # Todos esses atributos são utilizados para gerenciar o pedido na simulação, e o tempo de entrega inicial é 0 pois ainda não saiu do centro de distribuição.
        # O tempo de entrega será atualizado quando o pedido for entregue.
        self.order_id = order_id
        self.origin = origin
        self.destination = destination
        self.release_time = release_time
        self.due_time = due_time
        self.units = units
        self.delivery_time = 0

    def __str__(self):
        """
        String representation of the order.
        
        Returns:
            str: String describing the order with origin, destination, and units
        """
        # Aqui ele está definindo como o pedido será representado em forma de string, que é utilizado nos testes.
        # Isso facilita a visualização dos pedidos na simulação e nos testes.
        return f"Order {self.order_id}: {self.origin} -> {self.destination}, {self.units} units"
    
    def calculo_prioridade(self, now):
        """
        Calculate the priority of the order based on current time.
        
        Args:
            now (int): Current simulation time
            
        Returns:
            float: Priority score (higher means more urgent)
        """
        # Aqui ele está calculando a prioridade do pedido com base no tempo atual da simulação.
        # A prioridade é calculada como o inverso do tempo restante até o vencimento do pedido.
        # Isso significa que pedidos com prazos mais próximos terão prioridades mais altas.
        time_remaining = self.due_time - now
        if time_remaining <= 0:
            return float('inf')
