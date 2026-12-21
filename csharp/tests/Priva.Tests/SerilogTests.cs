using Priva.Serilog;
using Serilog;
using Serilog.Core;
using Serilog.Events;
using Serilog.Formatting;

namespace Priva.Tests;

/// <summary>O encaixe no Serilog: mesmos comportamentos do priva-log (RF09 e RF10).</summary>
public class SerilogTests
{
    private sealed class SaidaEmTexto(ITextFormatter formatador, TextWriter saida) : ILogEventSink
    {
        public void Emit(LogEvent logEvent) => formatador.Format(logEvent, saida);
    }

    private sealed class FormatadorQuebrado : ITextFormatter
    {
        public void Format(LogEvent logEvent, TextWriter output)
        {
            output.Write("CPF 123.456.789-09 escrito antes da falha");
            throw new InvalidOperationException("falhou");
        }
    }

    private static (Logger Logger, StringWriter Saida) Criar(ITextFormatter formatador)
    {
        var saida = new StringWriter();
        Logger logger = new LoggerConfiguration().WriteTo.Sink(new SaidaEmTexto(formatador, saida)).CreateLogger();
        return (logger, saida);
    }

    private const string Modelo = "{Level:u3} {Message:lj}{NewLine}{Exception}";

    [Fact]
    public void OcultaOsValoresDaMensagem()
    {
        var (logger, saida) = Criar(PrivaTextFormatter.ComTemplate(Modelo));

        logger.Error("CPF {Cpf} não encontrado", "123.456.789-09");

        Assert.Equal("ERR CPF [CPF] não encontrado" + Environment.NewLine, saida.ToString());
    }

    [Fact]
    public void OcultaOTextoDoErro()
    {
        var (logger, saida) = Criar(PrivaTextFormatter.ComTemplate(Modelo));

        logger.Error(new InvalidOperationException("CPF 123.456.789-09 já cadastrado"), "Erro ao cadastrar");

        string gravado = saida.ToString();
        Assert.Contains("InvalidOperationException", gravado);
        Assert.Contains("CPF [CPF] já cadastrado", gravado);
        Assert.DoesNotContain("123.456.789-09", gravado);
    }

    [Fact]
    public void OcultaCampoMarcadoELiberaCampoLiberado()
    {
        var (logger, saida) = Criar(PrivaTextFormatter.ComTemplate(Modelo, liberarCampos: ["numero_pedido"]));

        logger.Information("nome: Maria Teste, numero_pedido: 12345678901");

        Assert.Equal("INF nome: [OCULTO], numero_pedido: 12345678901" + Environment.NewLine, saida.ToString());
    }

    [Fact]
    public void OcultaCampoExtraMarcadoPeloProgramador()
    {
        var (logger, saida) = Criar(PrivaTextFormatter.ComTemplate(Modelo, ocultarCampos: ["cartao_x"]));

        logger.Information("cartao_x: 4111");

        Assert.Equal("INF cartao_x: [OCULTO]" + Environment.NewLine, saida.ToString());
    }

    [Fact]
    public void FalhaAoOcultarNaoGravaOOriginal()
    {
        var (logger, saida) = Criar(new PrivaTextFormatter(new FormatadorQuebrado()));

        logger.Information("qualquer coisa");

        string gravado = saida.ToString();
        Assert.Equal(PrivaTextFormatter.FalhaAoOcultar + Environment.NewLine, gravado);
        Assert.DoesNotContain("123.456.789-09", gravado);
    }

    [Fact]
    public void OcultaTambemNoJson()
    {
        var (logger, saida) = Criar(new PrivaTextFormatter(new global::Serilog.Formatting.Json.JsonFormatter()));

        logger.Information("Cadastro {Nome} {Cpf}", "Maria", "123.456.789-09");

        string gravado = saida.ToString();
        Assert.DoesNotContain("123.456.789-09", gravado);
        Assert.Contains("[CPF]", gravado);
    }

    [Fact]
    public void FormatadorOriginalNuloEUmErro() =>
        Assert.Throws<ArgumentNullException>(() => new PrivaTextFormatter(null!));
}
