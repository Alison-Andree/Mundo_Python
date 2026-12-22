
# ==========================================
# 🎨 BIBLIOTECA DE CORES E ESTILOS - PYTHON
# ==========================================

# ---------- RESET ----------
RESET = "\033[0m"

# ---------- ESTILOS DE TEXTO ----------
NORMAL = "\033[0m"
NEGRITO = "\033[1m"
FRACO = "\033[2m"
ITALICO = "\033[3m"
SUBLINHADO = "\033[4m"
PISCANDO = "\033[5m"
INVERTIDO = "\033[7m"
OCULTO = "\033[8m"
RISCADO = "\033[9m"


# ---------- CORES DE TEXTO ----------
PRETO = "\033[30m"
VERMELHO = "\033[31m"
VERDE = "\033[32m"
AMARELO = "\033[33m"
AZUL = "\033[34m"
MAGENTA = "\033[35m"
CIANO = "\033[36m"
BRANCO = "\033[37m"

# ---------- CORES CLARAS DE TEXTO ----------
CINZA = "\033[90m"
VERMELHO_CLARO = "\033[91m"
VERDE_CLARO = "\033[92m"
AMARELO_CLARO = "\033[93m"
AZUL_CLARO = "\033[94m"
MAGENTA_CLARO = "\033[95m"
CIANO_CLARO = "\033[96m"
BRANCO_INTENSO = "\033[97m"


# ---------- CORES DE FUNDO ----------
FUNDO_PRETO = "\033[40m"
FUNDO_VERMELHO = "\033[41m"
FUNDO_VERDE = "\033[42m"
FUNDO_AMARELO = "\033[43m"
FUNDO_AZUL = "\033[44m"
FUNDO_MAGENTA = "\033[45m"
FUNDO_CIANO = "\033[46m"
FUNDO_BRANCO = "\033[47m"

# ---------- CORES CLARAS DE FUNDO ----------
FUNDO_CINZA = "\033[100m"
FUNDO_VERMELHO_CLARO = "\033[101m"
FUNDO_VERDE_CLARO = "\033[102m"
FUNDO_AMARELO_CLARO = "\033[103m"
FUNDO_AZUL_CLARO = "\033[104m"
FUNDO_MAGENTA_CLARO = "\033[105m"
FUNDO_CIANO_CLARO = "\033[106m"
FUNDO_BRANCO_INTENSO = "\033[107m"


# ---------- FORMATAÇÃO PERSONALIZADA ----------

def formatar(texto, cor="", fundo="", estilo=""):
    """
    Formata um texto combinando cor, fundo e estilo.
    """
    return f"{estilo}{cor}{fundo}{texto}{RESET}"
