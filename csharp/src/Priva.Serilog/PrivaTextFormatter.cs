using Serilog.Events;
using Serilog.Formatting;
using Serilog.Formatting.Display;

namespace Priva.Serilog;

/// <summary>
/// Liga o Priva ao Serilog (ADR 0001): monta a frase com o formatador original e oculta os dados
/// antes de gravar. Use no lugar do formatador de qualquer saída que aceite um <see cref="ITextFormatter"/>:
/// <code>
/// .WriteTo.File(PrivaTextFormatter.ComTemplate("{Timestamp:o} [{Level:u3}] {Message:lj}{NewLine}{Exception}"), "sistema.log")
/// </code>
/// </summary>
public sealed class PrivaTextFormatter : ITextFormatter
{
    /// <summary>Gravado no lugar da frase quando algo dá errado ao ocultar (RF10).</summary>
    public const string FalhaAoOcultar = "[FALHA AO OCULTAR]";

    private readonly ITextFormatter _original;
    private readonly string[] _ocultarCampos;
    private readonly string[] _liberarCampos;

    public PrivaTextFormatter(
        ITextFormatter formatadorOriginal,
        IEnumerable<string>? ocultarCampos = null,
        IEnumerable<string>? liberarCampos = null)
    {
        _original = formatadorOriginal ?? throw new ArgumentNullException(nameof(formatadorOriginal));
        _ocultarCampos = (ocultarCampos ?? []).ToArray();
        _liberarCampos = (liberarCampos ?? []).ToArray();

        string? aviso = Codigo.AvisoDeChaveCurta();
        if (aviso is not null)
        {
            Console.Error.WriteLine(aviso);
        }
    }

    /// <summary>Formatador com o modelo de texto do Serilog (o mesmo do outputTemplate).</summary>
    public static PrivaTextFormatter ComTemplate(
        string outputTemplate,
        IEnumerable<string>? ocultarCampos = null,
        IEnumerable<string>? liberarCampos = null) =>
        new(new MessageTemplateTextFormatter(outputTemplate), ocultarCampos, liberarCampos);

    public void Format(LogEvent logEvent, TextWriter output)
    {
        string frase;
        try
        {
            // A frase já montada: mensagem, valores e o texto do erro (RF09).
            using var memoria = new StringWriter();
            _original.Format(logEvent, memoria);
            frase = Nucleo.Ocultar(memoria.ToString(), _ocultarCampos, _liberarCampos);
        }
        catch (Exception)
        {
            // Qualquer falha: nunca grava a frase original (RF10).
            frase = FalhaAoOcultar + Environment.NewLine;
        }

        output.Write(frase);
    }
}
