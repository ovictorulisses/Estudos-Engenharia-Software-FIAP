var boolean = true;
console.log(`A variável ${boolean} tem o tipo ${typeof(boolean)}`);

var boolean = 'true';
console.log(`A variável ${boolean} tem o tipo ${typeof(boolean)}`);

// usando var global
var nome = 'Prof Lucas';
var nome = 'Lucas Sousa';

// usando var local
function nomeDaFuncao() {
    var idade = 19;
    console.log(idade);
};

console.log(nome);
nomeDaFuncao();

const constante = 'constante';
console.log(constante);

// comparacao
var comparacao = '0' == 0;
console.log(comparacao)

// comparação identica
var comparacaoIdentica = '0' === 0;
console.log(comparacaoIdentica);

// operadores aritméticos

var mult = 2 * 5;
console.log(mult);

// operadores relacionais
// maior ou igual
var maiorOuIgual = 5 >= 2;
console.log(maiorOuIgual);

// operadores lógicos
// & - todos os valores devem ser true
var e = true && true;

// || - somente um valor deve ser true
// ! - inverte os valores
var inverte = !true;
console.log(inverte);