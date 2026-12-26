# Priva

Oculta dados pessoais brasileiros (CPF, CNPJ, e-mail, telefone e campos como `nome`) em um texto, **antes que ele seja gravado em um log**.

Se você usa Serilog, instale o pacote [`Priva.Serilog`](https://www.nuget.org/packages/Priva.Serilog), que já traz este.

```csharp
using Priva;

string seguro = Nucleo.Ocultar("Erro no cadastro do CPF 123.456.789-09");
// Erro no cadastro do CPF [CPF]
```

Com a variável de ambiente `PRIVA_CHAVE` (32 caracteres ou mais), o mesmo dado vira sempre o mesmo código, como `[CPF:48a522a8]`. A chave é um segredo: não a coloque no código nem no Git.

## Limites
- **Não garante que uma empresa cumpre a LGPD.** Ajuda a reduzir o risco.
- Não encontra nome ou diagnóstico em texto livre.
- Cada busca tem limite de 2 segundos. Se estourar, `Nucleo.Ocultar` lança `RegexMatchTimeoutException`: não grave o texto original nesse caso.

A lista de campos ocultados e os demais limites estão no [README do projeto](https://github.com/buenor877-ux/priva/blob/main/python/README.md). As regras são as mesmas do pacote Python.
