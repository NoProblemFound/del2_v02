# Skapa en egen uppgift: Bokutlåningssystem

Ett bokutlåningssystem låter användare låna böcker. Vid utlåning ska:

- Boken markeras som utlånad i databasen,
- En loggrad skapas via en loggtjänst.

## Uppgift
Skriv integrationstester som verifierar att:

1. Bokens status uppdateras korrekt.
2. Loggtjänst anropas när en bok lånas.
3. Samma bok inte kan lånas två gånger.
4. Systemet ska kunna identifiera om en bok återlämnas efter förfallodatum

## Krav

- Använd `@pytest.mark.integration`.
- Använd en **spy** för att kontrollera att loggtjänsten anropas exakt en gång.
- Testerna ska verifiera samspelet mellan bokutlåningstjänsten, databasen och loggtjänsten.
- Skriv ett integrationstest som verifierar att en sen återlämning registreras korrekt.
