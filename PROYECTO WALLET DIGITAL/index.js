//Aca comienza el script que da funcion al fomulario de acceso//
$(document).ready(function () {

    $('#loginform').submit(function (e) {
        e.preventDefault();
        //Aca se indica las variables validas para email y contraseña//
        let emailValido = "Vale@123.cl";
        let contraseñaValida = "hola";

        //Aca se indica que el email ingresado y clave ingresada corresponden al dato que ingresa el cliente en el formulario de acceso//
        let emailIngresado = $('#emailIngresado').val();
        let contraseñaIngresada = $('#contraseñaIngresada').val();
        //Esta funcionalidad valida que los datos ingresados sean validos//
        if (emailIngresado === emailValido && contraseñaIngresada === contraseñaValida) {
            mostrarAlerta();
            //Si el dato ingresado es valido, luego de un momento se reenvia a la pantalla menu//
            setTimeout(function () {
                window.location.href = 'menu.html';
            }, 1500);
        }
        //Si el dato ingresado no es valido, arroja un mensaje de Error//
        else {
            mostrarAlerta1();
        }
    });

});
//Aca comienzan las funciones de alerta de los botones de Login y Menu//
//Esta funcion corresponde al boton Enviar en login, para el caso de datos ingresados validos//
function mostrarAlerta() {
    $('#alerta').html(`<div class="alert alert-success" role="alert">
  <div>Ingreso Exitoso!</div>`);
}
//Esta funcion corresponde al boton Enviar en login, para el caso de datos ingresados no validos//
function mostrarAlerta1() {
    $('#alerta').html(`<div class="alert alert-danger" role="alert">
  <div>Error! datos ingresados incorrectos, favor vuelva a intentar</div>`);
}
//Esta funcion corresponde al boton Depositar en menu, entrega el mensaje y redirige a la pantalla para depositar//
function depositar() {
    $('#alertadeposito').html(`<div class="alert alert-info" role="alert">
        <h4 class="alert-heading">Buena elección!</h4>
        <p>Estas siendo redirigido a la sección Depósito</p>
    </div>`);
    setTimeout(function () {
        window.location.href = 'deposit.html';
    }, 2000);
}
//Esta funcion corresponde al boton Enviar dinero en menu, entrega el mensaje y redirige a la pantalla para Enviar//
function enviar() {
    $('#alertaenvio').html(`<div class="alert alert-success" role="alert">
        <h4 class="alert-heading">Quiero enviar dinero!</h4>
        <p>Estas siendo redirigido a la sección de Envío de dinero</p></div>`);
    setTimeout(function () {
        window.location.href = 'sendmoney.html';
    }, 2000);
}
//Esta funcion corresponde al boton Ultimos movimientos en menu, entrega el mensaje y redirige a la pantalla para ver movimientos//
function movimientos() {
    $('#alertahistorial').html(`<div class="alert alert-warning" role="alert">
        <h4 class="alert-heading">Siempre es bueno conocer tus movimientos!</h4>
        <p>Estas siendo redirigido a tu historial de movimientos</p>
    </div>`);
    setTimeout(function () {
        window.location.href = 'transactions.html';
    }, 2000);
}
