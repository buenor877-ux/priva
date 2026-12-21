using System.Text.Json;

namespace Priva.Tests;

/// <summary>Lê os arquivos de casos de teste da pasta casos/, compartilhada com o Python.</summary>
internal static class Casos
{
    public static JsonElement Carregar(string nome)
    {
        string arquivo = Path.Combine(AppContext.BaseDirectory, "casos", $"{nome}.json");
        using JsonDocument documento = JsonDocument.Parse(File.ReadAllText(arquivo));
        return documento.RootElement.Clone();
    }

    private static IEnumerable<JsonElement> Lista(string arquivo, string grupo) =>
        Carregar(arquivo).GetProperty(grupo).EnumerateArray();

    public static string Texto(this JsonElement caso, string propriedade) => caso.GetProperty(propriedade).GetString()!;

    public static string[] Lista(this JsonElement caso, string propriedade) =>
        caso.TryGetProperty(propriedade, out JsonElement valor)
            ? valor.EnumerateArray().Select(e => e.GetString()!).ToArray()
            : [];

    /// <summary>Entrada e esperado: a descrição vem primeiro para aparecer no resultado do teste.</summary>
    public static TheoryData<string, string, string> EntradaEsperado(string arquivo, string grupo)
    {
        var dados = new TheoryData<string, string, string>();
        foreach (JsonElement caso in Lista(arquivo, grupo))
        {
            dados.Add(caso.Texto("descricao"), caso.Texto("entrada"), caso.Texto("esperado"));
        }

        return dados;
    }

    /// <summary>Casos de alarme falso: a saída tem que ser igual à entrada.</summary>
    public static TheoryData<string, string> AlarmeFalso(string arquivo, string grupo = "alarme_falso")
    {
        var dados = new TheoryData<string, string>();
        foreach (JsonElement caso in Lista(arquivo, grupo))
        {
            dados.Add(caso.Texto("descricao"), caso.Texto("entrada"));
        }

        return dados;
    }

    public static TheoryData<string, string, bool> Digito(string arquivo, string campo)
    {
        var dados = new TheoryData<string, string, bool>();
        foreach (JsonElement caso in Lista(arquivo, "digito_verificador"))
        {
            dados.Add(caso.Texto("descricao"), caso.Texto(campo), caso.GetProperty("valido").GetBoolean());
        }

        return dados;
    }

    /// <summary>Todos os casos "ocultar" de CPF, CNPJ, e-mail e telefone, rodados no núcleo inteiro.</summary>
    public static TheoryData<string, string, string> DeCadaTipo()
    {
        var dados = new TheoryData<string, string, string>();
        foreach (string arquivo in new[] { "cpf", "cnpj", "email", "telefone" })
        {
            foreach (JsonElement caso in Lista(arquivo, "ocultar"))
            {
                dados.Add(caso.Texto("descricao"), caso.Texto("entrada"), caso.Texto("esperado"));
            }
        }

        return dados;
    }

    /// <summary>Casos de campos com opções (liberar e campos extras).</summary>
    public static TheoryData<string, string, string, string[], string[]> ComOpcoes()
    {
        var dados = new TheoryData<string, string, string, string[], string[]>();
        foreach (JsonElement caso in Lista("campos", "com_opcoes"))
        {
            dados.Add(
                caso.Texto("descricao"), caso.Texto("entrada"), caso.Texto("esperado"),
                caso.Lista("ocultar_campos_extra"), caso.Lista("liberar_campos"));
        }

        return dados;
    }
}
