namespace Priva.Tests;

public class CpfTests
{
    public static TheoryData<string, string, bool> Digitos => Casos.Digito("cpf", "numeros");
    public static TheoryData<string, string, string> Ocultar => Casos.EntradaEsperado("cpf", "ocultar");

    [Theory, MemberData(nameof(Digitos))]
    public void DigitoVerificador(string descricao, string numeros, bool valido)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(valido, Cpf.Valido(numeros));
    }

    [Theory, MemberData(nameof(Ocultar))]
    public void OcultarCpf(string descricao, string entrada, string esperado)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Cpf.Ocultar(entrada));
    }
}
