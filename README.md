# Validação de propostas

Exemplo do grupo 1 — Desenho de Sistemas de Informação (MGSI, Iscte-IUL), Parte 2 «XP & Ferramentas».

## Modelo de classes (UML)

```mermaid
classDiagram
    class Analista {
        +nome: String
        +validar(p: Proposta, acao: String)
    }
    class Proposta {
        +id: int
        +valor: String
        +estado: Estado
    }
    class Validacao {
        +data: Date
        +acao: String
        +correcao: String
    }
    class Estado {
        <<enumeration>>
        PROPOSTA
        ACEITE
        CORRIGIDA
        REJEITADA
    }
    Analista "1" --> "0..*" Validacao : faz
    Proposta "1" *-- "0..*" Validacao : regista
    Proposta --> Estado
```
