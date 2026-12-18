const api = "http://127.0.0.1:5000";

/*
  --------------------------------------------------------------------------------------
  Converte a resposta do formulário (sim/não) para o booleano esperado pela API
  --------------------------------------------------------------------------------------
*/
const parseSimNao = (value) => {
  const normalized = value.trim().toLowerCase();
  if (["sim", "s", "true", "1", "yes"].includes(normalized)) {
    return "true";
  }
  if (["não", "nao", "n", "false", "0", "no"].includes(normalized)) {
    return "false";
  }
  return null;
}

/*
  --------------------------------------------------------------------------------------
  Função para criar um perfil no servidor via requisição POST
  --------------------------------------------------------------------------------------
*/
const postItem = async (perfil) => {
  const formData = new FormData();
  formData.append("nome", perfil.nome);
  formData.append("email", perfil.email);
  formData.append("moradia", perfil.moradia);
  formData.append("nivelAtividade", perfil.nivelAtividade);
  formData.append("temCriancas", perfil.temCriancas);
  formData.append("temPets", perfil.temPets);

  let url = api + "/adotante";
  const response = await fetch(url, {
    method: "post",
    body: formData
  });
  const data = await response.json().catch(() => ({}));
  return { ok: response.ok, status: response.status, data };
}

/*
  --------------------------------------------------------------------------------------
  Função para adicionar um novo perfil de adotante
  --------------------------------------------------------------------------------------
*/
const newItem = async () => {
  let nome = document.getElementById("newInput").value.trim();
  let email = document.getElementById("newEmail").value.trim();
  let moradia = document.getElementById("newPlace").value.trim();
  let nivelAtividade = document.getElementById("newActivity").value.trim();
  let temCriancas = parseSimNao(document.getElementById("newKids").value);
  let temPets = parseSimNao(document.getElementById("newPet").value);

  if (nome === "" || email === "" || moradia === "" || nivelAtividade === "") {
    alert("Preencha nome, email, moradia e nível de atividade.");
  } else if (temCriancas === null || temPets === null) {
    alert("Em Tem Crianças e Tem Pets, informe sim ou não.");
  } else {
    const result = await postItem({ nome, email, moradia, nivelAtividade, temCriancas, temPets });
    if (result.status === 409) {
      alert("Já existe um perfil com esse email.");
      return;
    }
    if (!result.ok) {
      alert("Não foi possível criar o perfil.");
      return;
    }
    document.getElementById("newInput").value = "";
    document.getElementById("newEmail").value = "";
    document.getElementById("newPlace").value = "";
    document.getElementById("newActivity").value = "";
    document.getElementById("newKids").value = "";
    document.getElementById("newPet").value = "";
    await showMatches(email);
    alert("Perfil criado!");
  }
}

/*
  --------------------------------------------------------------------------------------
  Função para localizar um perfil existente pelo email e mostrar a compatibilidade
  --------------------------------------------------------------------------------------
*/
const findProfile = async () => {
  let email = document.getElementById("newEmail").value.trim();

  if (email === "") {
    alert("Informe o email do perfil.");
    return;
  }

  let url = api + "/adotante?email=" + encodeURIComponent(email);
  const response = await fetch(url, { method: "get" });
  const data = await response.json().catch(() => ({}));

  if (!response.ok) {
    alert("Perfil não encontrado.");
    return;
  }

  document.getElementById("newInput").value = data.nome || "";
  document.getElementById("newEmail").value = data.email || email;
  document.getElementById("newPlace").value = data.moradia || "";
  document.getElementById("newActivity").value = data.nivelAtividade || "";
  document.getElementById("newKids").value = labelSimNao(data.temCriancas);
  document.getElementById("newPet").value = labelSimNao(data.temPets);
  await showMatches(data.email || email);
}

/*
  --------------------------------------------------------------------------------------
  Função para buscar e exibir os pets em ordem decrescente de compatibilidade
  --------------------------------------------------------------------------------------
*/
const showMatches = async (email) => {
  let url = api + "/compatibilidade?email=" + encodeURIComponent(email);
  const response = await fetch(url, { method: "get" });
  const data = await response.json().catch(() => ({}));
  const section = document.getElementById("matches");
  const list = document.getElementById("matchList");
  list.innerHTML = "";

  if (!response.ok || !data.pets || data.pets.length === 0) {
    const item = document.createElement("li");
    item.textContent = "Nenhum pet cadastrado para comparar.";
    list.appendChild(item);
    section.hidden = false;
    return;
  }

  data.pets.forEach((pet) => {
    const item = document.createElement("li");
    const score = document.createElement("span");
    score.className = "score";
    score.textContent = pet.compatibilidade + "%";
    item.appendChild(score);
    item.appendChild(document.createTextNode(
      " " + pet.nome + " — " + pet.especie + ", " + pet.porte + ", energia " + pet.energia
    ));
    list.appendChild(item);
  });
  section.hidden = false;
}

/*
  --------------------------------------------------------------------------------------
  Função para buscar e exibir os pets cadastrados
  --------------------------------------------------------------------------------------
*/
const labelSimNao = (value) => value ? "sim" : "não";

const showPets = async () => {
  let url = api + "/pets";
  const response = await fetch(url, { method: "get" });
  const data = await response.json().catch(() => ({}));
  const list = document.getElementById("petList");
  list.innerHTML = "";

  if (!response.ok || !data.pets || data.pets.length === 0) {
    const item = document.createElement("li");
    item.textContent = "Nenhum pet cadastrado.";
    list.appendChild(item);
    return;
  }

  data.pets.forEach((pet) => {
    const item = document.createElement("li");
    const name = document.createElement("span");
    name.className = "score";
    name.textContent = pet.nome;
    item.appendChild(name);
    item.appendChild(document.createTextNode(
      " — " + pet.especie + ". Porte: " + pet.porte + ". Energia: " + pet.energia
      + ". Crianças: " + labelSimNao(pet.aceitaCriancas)
      + ". Outros pets: " + labelSimNao(pet.aceitaPets)
    ));
    list.appendChild(item);
  });
}

showPets();
document.getElementById("createProfile").addEventListener("click", newItem);
document.getElementById("findProfile").addEventListener("click", findProfile);
