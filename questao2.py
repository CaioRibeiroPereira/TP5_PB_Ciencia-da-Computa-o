CAPACIDADE_SERVIDOR = 100

VMS_SOLICITADAS = [
48, 12, 35, 22, 17, 65, 8, 42, 53, 29,
14, 38, 47, 19, 25, 61, 33, 9, 55, 23,
44, 16, 50, 31, 11, 28, 58, 41, 13, 37,
62, 21, 45, 18, 26, 52, 34, 7, 49, 20,
39, 15, 57, 32, 12, 27, 54, 43, 10, 36,
60, 24, 46, 16, 22, 51, 30, 8, 40, 25
]


# NEXT FIT
def next_fit(vms):

    servidores = []
    servidor_atual = []
    uso_atual = 0

    for vm in vms:

        if uso_atual + vm <= CAPACIDADE_SERVIDOR:
            servidor_atual.append(vm)
            uso_atual += vm

        else:
            servidores.append(servidor_atual)

            servidor_atual = [vm]
            uso_atual = vm

    servidores.append(servidor_atual)

    return servidores


# FIRST FIT DECREASING
def first_fit_decreasing(vms):

    vms = sorted(vms, reverse=True)

    servidores = []

    for vm in vms:

        alocada = False

        for servidor in servidores:

            if sum(servidor) + vm <= CAPACIDADE_SERVIDOR:
                servidor.append(vm)
                alocada = True
                break

        if not alocada:
            servidores.append([vm])

    return servidores


nextfit = next_fit(VMS_SOLICITADAS)
ffd = first_fit_decreasing(VMS_SOLICITADAS)

print("*" * 50)
print("RESULTADO DA ALOCAÇÃO (HEURÍSTICAS)")
print("*" * 50)

print("\n[Heurística Next-Fit]")
print("Servidores utilizados:", len(nextfit))

print(
    "Servidor 1:",
    nextfit[0],
    f"(Total: {sum(nextfit[0])}/100 GB)"
)

print("\n[Heurística First-Fit Decreasing]")
print("Servidores utilizados:", len(ffd))

print(
    "Servidor 1:",
    ffd[0],
    f"(Total: {sum(ffd[0])}/100 GB)"
)

economia = len(nextfit) - len(ffd)

print("\nConclusão:")
print(
    f"A heurística First-Fit Decreasing economizou "
    f"{economia} servidores em relação à Next-Fit."
)
