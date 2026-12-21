// Programa de exemplo: um cadastro que grava log com dados pessoais e quebra no meio.
//
// Rodar (dentro da pasta csharp):
//     dotnet run --project exemplos/Cadastro
//
// Depois abra o arquivo cadastro.log: nenhum dado pessoal aparece (nomes viram [OCULTO])
// e o número do pedido continua visível, porque foi liberado.
// Todos os dados são fictícios.

using Priva.Serilog;
using Serilog;
using Serilog.Core;

string caminhoDoLog = args.Length > 0 ? args[0] : "cadastro.log";

// O Priva entra no lugar do formatador da saída. O número do pedido não é dado pessoal: liberado (RF07).
var formatador = PrivaTextFormatter.ComTemplate(
    "{Timestamp:yyyy-MM-dd HH:mm:ss} {Level:u3} {Message:lj}{NewLine}{Exception}",
    liberarCampos: ["numero_pedido"]);

using (Logger log = new LoggerConfiguration()
    .MinimumLevel.Debug()
    .WriteTo.File(formatador, caminhoDoLog)
    .CreateLogger())
{
    var clientes = new List<Dictionary<string, string>>
    {
        new()
        {
            ["nome"] = "Maria Teste", ["cpf"] = "123.456.789-09", ["email"] = "maria@exemplo.com",
            ["numero_pedido"] = "12345678901", ["telefone"] = "(45) 99999-0000",
        },
        new()
        {
            ["nome"] = "Loja Exemplo", ["cnpj"] = "12.ABC.345/01DE-35", ["email"] = "contato@exemplo.com.br",
            ["telefone"] = "(45) 3333-0000",
        },
        // cadastro com defeito: sem e-mail, vai dar erro de verdade
        new() { ["nome"] = "João Teste", ["cpf"] = "11144477735" },
    };

    foreach (var cliente in clientes)
    {
        try
        {
            string documento = cliente.GetValueOrDefault("cpf") ?? cliente["cnpj"];
            log.Debug("Recebido do formulário: {@Cliente}", cliente);
            log.Information("Cadastrando documento {Documento}, e-mail {Email}", documento, cliente["email"]);
            log.Information("numero_pedido: {Pedido}", cliente.GetValueOrDefault("numero_pedido") ?? "sem pedido");
        }
        catch (KeyNotFoundException erro)
        {
            log.Error(erro, "Erro ao cadastrar {Cliente}", string.Join(", ", cliente.Select(c => $"{c.Key}: {c.Value}")));
        }
    }
}
