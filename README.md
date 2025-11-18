# ASCII Animation Server (Railway Ready)

## Deploy su Railway (gratuito)

1. Vai su https://railway.app
2. Crea un nuovo progetto → Deploy → Upload
3. Carica questo ZIP
4. Railway rileverà automaticamente:
   - server.py
   - requirements.txt
   - Procfile
5. Dopo il deploy, avrai un URL pubblico:
   https://tuo-progetto.up.railway.app

## Usarlo con curl

```
curl https://tuo-progetto.up.railway.app
```

## Accorciarlo con Bitly

1. Vai su https://bitly.com
2. Incolla il link Railway
3. Usa:

```
curl -L https://bit.ly/XXXXX
```
