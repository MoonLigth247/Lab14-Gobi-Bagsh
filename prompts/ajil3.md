# Ажил 3 — Self-healing ба семантик локатор

- **AI туслах:** Antigravity (Gemini 4 Hydrogen)
- **Огноо:** 2026-12-17

## Prompt

```text
demo-v1.html дээр ажиллаж байсан `#loginBtn` локатор demo-v2.html дээр эвдэрч TimeoutError өгөв.
Дараах demo-v2.html DOM-ыг шинжлээд эвдэрсэн `#loginBtn` локаторын оронд шинэ локатор санал болгож, итгэлцлийн үндэслэлээ тайлбарлана уу.

<header><h1>Тавтай морил</h1></header>
<main>
  <form class="auth-form">
    <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
    <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
    <button class="btn btn-primary" type="submit">Нэвтрэх</button>
  </form>
</main>
```

## AI-ийн хариулт ба санал

- **Санал болгосон CSS локатор (self-healing):** `form.auth-form button[type="submit"].btn-primary` (эсвэл товчоор `button.btn.btn-primary[type="submit"]`)
- **Итгэлцлийн үндэслэл (Өндөр — ~90%):**
  1. `demo-v2.html` дотор `<form class="auth-form">` маягт ганцхан байгаа бөгөөд дотор нь `type="submit"` шинж чанартай `<button>` ганц байна.
  2. `class="btn btn-primary"` нь анхдагч үйлдлийн (primary action) товч гэдгийг илэрхийлж байгаа тул өөр жижиг товч нэмэгдсэн ч давхцах магадлал бага.
  3. Гэсэн хэдий ч CSS класс (`.btn-primary`) эсвэл маягтын бүтэц ирээдүйд дахин өөрчлөгдвөл эвдрэх эрсдэл хэвээр байх тул харагдах текст ба үүрэгт тулгуурласан `getByRole('button', { name: 'Нэвтрэх' })` семантик локатор нь урт хугацаанд илүү тогтвортой байна.
