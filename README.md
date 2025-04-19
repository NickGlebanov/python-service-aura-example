# aura-translation-service

## Запуск 

```shell
uvicorn app.main:app --reload
```


## Smoke test

```shell
curl -X POST "http://localhost:8000/translate" \
     -H "Content-Type: application/json" \
     -H "x-api-key: test-api-key-1" \
     -d '{"words": ["hello", "world"]}'

```