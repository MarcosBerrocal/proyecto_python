def message_formatter(texto, tipo):
    if tipo == 'info':
        return '\033[44m' + ' ' + texto + ' ' + '\033[0m'
    if tipo == 'warning':
        return '\033[43m\033[31m' + ' ' + texto + ' ' + '\033[0m'
    if tipo == 'error':
        return '\033[41m' + ' ' + texto + ' ' + '\033[0m'
    if tipo == 'success':
        return '\033[42m' + ' ' + texto + ' ' + '\033[0m'

    return '\033[0m' + ' ' + texto + ' ' + '\033[0m'