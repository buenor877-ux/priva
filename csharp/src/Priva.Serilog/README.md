# Priva.Serilog

Liga o [Priva](https://www.nuget.org/packages/Priva) ao Serilog: CPF, CNPJ, e-mail, telefone e campos como `nome` são ocultados **antes que o log seja gravado**, inclusive o texto das exceções.

```powershell
dotnet add package Priva.Serilog
```

```csharp
using Priva.Serilog;
using Serilog;

Log.Logger = new LoggerConfiguration()
    .WriteTo.File(PrivaTextFormatter.ComTemplate("{Message:lj}{NewLine}{Exception}"), "sistema.log")
    .CreateLogger();

Log.Information("Cadastrando {Cpf}", "123.456.789-09");
// grava: Cadastrando [CPF]
```

## Limites
- **Só ficam protegidas as saídas configuradas com este formatador.** Cada `WriteTo` precisa dele. Saídas que não aceitam um formatador, como as que enviam dados estruturados a outro serviço, ficam sem proteção.
- **Não garante que uma empresa cumpre a LGPD.** Ajuda a reduzir o risco.
- Não encontra nome ou diagnóstico em texto livre.
- Se algo falhar ao ocultar, é gravado `[FALHA AO OCULTAR]` no lugar da mensagem.

As regras são as mesmas do [pacote Python](https://github.com/buenor877-ux/priva/blob/main/python/README.md).
