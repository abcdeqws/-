export type LogLevel = 'debug' | 'info' | 'warn' | 'error'

export interface LogContext {
  [key: string]: unknown
}

export interface LogTransport {
  log(level: LogLevel, message: string, context?: LogContext): void
}

class ConsoleTransport implements LogTransport {
  log(level: LogLevel, message: string, context?: LogContext): void {
    const prefix = `[RuyiBigScreen][${level.toUpperCase()}]`
    const payload = context ? [prefix, message, context] : [prefix, message]

    switch (level) {
      case 'debug':
        console.debug(...payload)
        break
      case 'info':
        console.info(...payload)
        break
      case 'warn':
        console.warn(...payload)
        break
      case 'error':
        console.error(...payload)
        break
    }
  }
}

class Logger {
  private transports: LogTransport[] = [new ConsoleTransport()]
  private readonly isDev = import.meta.env.DEV

  addTransport(transport: LogTransport): void {
    this.transports.push(transport)
  }

  private emit(level: LogLevel, message: string, context?: LogContext): void {
    if (!this.isDev && level === 'debug') {
      return
    }

    this.transports.forEach((transport) => transport.log(level, message, context))
  }

  debug(message: string, context?: LogContext): void {
    this.emit('debug', message, context)
  }

  info(message: string, context?: LogContext): void {
    this.emit('info', message, context)
  }

  warn(message: string, context?: LogContext): void {
    this.emit('warn', message, context)
  }

  error(message: string, context?: LogContext): void {
    this.emit('error', message, context)
  }
}

export const logger = new Logger()
