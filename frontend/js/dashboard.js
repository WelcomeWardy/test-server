async function saveNote() {

    const note =
        document.getElementById(
            "note"
        ).value

    const token =
        localStorage.getItem(
            "token"
        )

    const res = await fetch(
        "/api/store_note",
        {
            method: "POST",

            headers: {

                "Content-Type":
                "application/json",

                "Authorization":
                "Bearer " + token
            },

            body: JSON.stringify({
                note
            })
        }
    )

    const data = await res.json()

    document.getElementById(
        "output"
    ).innerText =
        JSON.stringify(
            data,
            null,
            2
        )
}

async function rsaEncrypt() {

    const note =
        document.getElementById(
            "note"
        ).value

    const res = await fetch(
        "/api/rsa_encrypt",
        {
            method: "POST",

            headers: {
                "Content-Type":
                "application/json"
            },

            body: JSON.stringify({
                message: note
            })
        }
    )

    const data = await res.json()

    document.getElementById(
        "output"
    ).innerText =
        JSON.stringify(
            data,
            null,
            2
        )
}

async function eccSign() {

    const note =
        document.getElementById(
            "note"
        ).value

    const res = await fetch(
        "/api/ecc_sign",
        {
            method: "POST",

            headers: {
                "Content-Type":
                "application/json"
            },

            body: JSON.stringify({
                message: note
            })
        }
    )

    const data = await res.json()

    document.getElementById(
        "output"
    ).innerText =
        JSON.stringify(
            data,
            null,
            2
        )
}
