# ДЗ №4 · Apache Spark UI

```sh
bash fetch-data.sh
docker compose up -d spark spark2 spark3
docker compose logs -f spark spark2 spark3
```

Дочекайтеся напису `UI ready` для кожного Spark. Відкрийте Jobs і зробіть три скриншоти з усіма завершеними Jobs.

| Варіант | Spark UI | Очікувано |
| --- | --- | --- |
| Фінальний collect | http://localhost:4040/jobs/ | 5 |
| Проміжний і фінальний collect | http://localhost:4041/jobs/ | 8 |
| Два collect і cache | http://localhost:4042/jobs/ | 7 |

Дві початкові Jobs пов’язані з читанням CSV із заголовком і визначенням схеми. У цьому плані з AQE перший action проходить через матеріалізацію двох shuffle та видачу результату. Другий action без кешу знову виконує потрібну йому гілку плану. З `cache()` перший action матеріалізує агрегований DataFrame, а наступний фільтрує кешовані партиції.

У каталозі `screenshots/` є три знімки Spark UI. Вони також зібрані в `ДЗ4_Kolomiiets_Yevhenii_Mykolaiovych.docx` для здачі разом із посиланням на репозиторій. Після повторного запуску зупиніть Spark командою `docker compose stop`.
