# Importa bibliotecas necessárias
import time                 # Para medir o tempo de execução
import math                 # Para cálculos matemáticos (como raiz quadrada)
from multiprocessing import Pool, cpu_count  # Para paralelizar o código

# === Função para verificar se um número é primo ===
def is_prime(n):
    if n < 2:               # Números menores que 2 não são primos
        return False
    for i in range(2, int(math.sqrt(n)) + 1):  # Testa divisores até a raiz quadrada de n
        if n % i == 0:      # Se for divisível por algum número, não é primo
            return False
    return True              # Caso contrário, é primo


# === Versão SEQUENCIAL (um processo apenas) ===
def find_primes_serial(limit):
    primes = []             # Lista para armazenar números primos encontrados
    for n in range(2, limit + 1):   # Percorre todos os números até o limite
        if is_prime(n):     # Se o número for primo
            primes.append(n) # Adiciona à lista de primos
    return primes            # Retorna todos os primos encontrados


# === Função auxiliar para a versão paralela ===
def find_primes_in_range(args):
    start, end = args        # Recebe uma tupla com o intervalo (início e fim)
    local_primes = []        # Lista local para armazenar primos deste intervalo
    for n in range(start, end + 1): # Percorre o intervalo designado
        if is_prime(n):      # Verifica se é primo
            local_primes.append(n)
    return local_primes      # Retorna os primos encontrados neste pedaço


# === Versão PARALELA (divide o trabalho entre vários núcleos da CPU) ===
def find_primes_parallel(limit):
    num_processes = cpu_count()  # Obtém o número total de núcleos da CPU
    chunk_size = limit // num_processes  # Divide o limite em partes iguais
    # Cria intervalos (tuplas) para cada processo, começando em 2
    ranges = [(i * chunk_size + 2, (i + 1) * chunk_size + 1) for i in range(num_processes)]
    ranges[-1] = (ranges[-1][0], limit)  # O último intervalo vai até o limite exato

    # Cria um pool de processos (um grupo de subprocessos para trabalhar em paralelo)
    with Pool(processes=num_processes) as pool:
        # Executa a função find_primes_in_range em paralelo para cada intervalo
        results = pool.map(find_primes_in_range, ranges)

    # Unifica os resultados vindos de todos os processos
    primes = []
    for r in results:
        primes.extend(r)     # Junta todos os primos encontrados em uma única lista
    return sorted(primes)    # Retorna a lista completa de primos, ordenada


# === TESTE COMPARATIVO ===
if __name__ == "__main__":    # Executa apenas se o arquivo for rodado diretamente
    N = 200_000               # Limite superior: buscar primos até 200 mil

    print("=== EXECUÇÃO SEQUENCIAL ===")
    start = time.time()       # Marca o tempo inicial
    serial_primes = find_primes_serial(N)  # Executa a versão sequencial
    serial_time = time.time() - start      # Calcula o tempo total
    print(f"Tempo serial: {serial_time:.4f}s | Total de primos: {len(serial_primes)}")

    print("\n=== EXECUÇÃO PARALELA ===")
    start = time.time()       # Marca o tempo inicial novamente
    parallel_primes = find_primes_parallel(N)  # Executa a versão paralela
    parallel_time = time.time() - start        # Calcula o tempo total
    print(f"Tempo paralelo: {parallel_time:.4f}s | Total de primos: {len(parallel_primes)}")

    # Mostra a comparação entre os tempos
    print("\n=== COMPARAÇÃO ===")
    print(f"Aceleração: {serial_time/parallel_time:.2f}x mais rápido (dependendo da CPU)")
    # Verifica se os resultados são os mesmos em ambas as execuções
    print("Resultados consistentes:", serial_primes == parallel_primes)
