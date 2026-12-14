const formulario = document.getElementById("formulario");
const resultado = document.getElementById("resultado");

formulario.addEventListener("submit", async (evento) =>{
  evento.preventDefault();
  

  const f = formulario.elements;
  const datos = {
    TransactionAmt: Number(f.TransactionAmt.value),
    hora_aprox: Number(f.hora_aprox.value),
    tiene_identidad: f.tiene_identidad.checked ? 1 : 0,
  };
  for (const campo of ["ProductCD", "card4", "card6", "P_emaildomain",
                       "M4", "DeviceType", "id_30", "id_31"]){
    datos[campo] = f[campo].value || null;
  }
  
  resultado.innerHTML= "<h2>Resultado</h2><p>|Consultando el modelo...|</p>";

  try {

    const respuesta = await fetch("/predecir",{
      method: "POST",
      headers: { "Content-Type": "application/json"},
      body: JSON.stringify(datos),
    });
    const r = await respuesta.json();
    if (!respuesta.ok) throw new Error(JSON.stringify(r.detail));

    
    const porcentaje = (r.probabilidad_fraude * 100).toFixed(1);
    resultado.className = r.prediccion === 1 ? "fraude" : "legitima";

    resultado.innerHTML = `
      <h2>Resultado</h2>
      
      <p class="veredicto">${r.etiqueta}</p>
      <p> Probabildiad de Fraude: <b> ${porcentaje} %</b></p>
      <details>

        <summary> verificar Comunicacion con la API </summary>
        <p>Enviando a POST /predecir: </p>
        <pre>${JSON.stringify(datos, null, 2)}</pre>
        <p>Respuesta de FastAPI: </p>
        <pre> ${JSON.stringify(r, null, 2)}</pre>
     </details>`;
  }catch (error){
   resultado.className = "";
   resultado.innerHTML = `<h2>Resultado</h2><p>Error: ${error.message}</p>`;
  }
 });
