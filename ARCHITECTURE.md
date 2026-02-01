# Architecture Documentation

## Overview

This project implements Clean Architecture principles, ensuring separation of concerns, testability, and maintainability. The architecture is organized into distinct layers, each with specific responsibilities.

## Clean Architecture Principles

### 1. Independence of Frameworks
The business logic doesn't depend on Streamlit, LiteLLM, or any other framework. These are just tools that can be replaced.

### 2. Testability
Business rules can be tested without UI, database, web server, or any external element.

### 3. Independence of UI
The UI can change without changing the rest of the system. Streamlit could be replaced with FastAPI, Flask, or any other framework.

### 4. Independence of External Agencies
Business rules don't know anything about outside interfaces. LiteLLM could be replaced with OpenAI, Anthropic, or any other LLM provider.

## Layer Structure

```
┌─────────────────────────────────────────┐
│          Presentation Layer             │
│         (Streamlit UI)                  │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│          Use Cases Layer                │
│     (Application Business Rules)        │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│          Domain Layer                   │
│    (Enterprise Business Rules)          │
│  ┌──────────────┬──────────────┐       │
│  │   Entities   │  Interfaces  │       │
│  └──────────────┴──────────────┘       │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│       Infrastructure Layer              │
│   (External Interfaces & I/O)           │
└─────────────────────────────────────────┘
```

## Layer Descriptions

### 1. Domain Layer (`src/domain/`)

**Purpose**: Contains enterprise business logic and core business rules.

#### Entities (`src/domain/entities/`)
- **CVData**: Main aggregate representing a complete CV
- **PersonalInfo**: Personal information entity
- **Education**: Education history entity
- **WorkExperience**: Work experience entity
- **Skill**: Skill entity

**Characteristics**:
- No dependencies on other layers
- Pure data structures with business validation
- Uses Pydantic for data validation
- Immutable business rules

#### Interfaces (`src/domain/interfaces/`)
- **LLMService**: Abstract interface for LLM operations
- **DocumentParser**: Abstract interface for document parsing

**Characteristics**:
- Define contracts for external services
- Enable dependency inversion
- No implementation details

### 2. Use Cases Layer (`src/use_cases/`)

**Purpose**: Contains application-specific business rules.

#### ExtractCVUseCase
- Orchestrates the CV extraction workflow
- Coordinates between domain and infrastructure layers
- Implements the main business process

**Characteristics**:
- Depends on domain interfaces
- Independent of frameworks and tools
- Testable without external dependencies

**Flow**:
```
1. Receive file path
2. Validate file type (via DocumentParser interface)
3. Parse document to text (via DocumentParser)
4. Extract structured data (via LLMService interface)
5. Return CVData entity
```

### 3. Infrastructure Layer (`src/infrastructure/`)

**Purpose**: Implements external interfaces and handles I/O.

#### LiteLLMService
- Concrete implementation of LLMService interface
- Handles LiteLLM API communication
- Converts text to structured CVData

**Features**:
- JSON mode for structured output
- Configurable model and temperature
- Comprehensive error handling

#### DocumentParserImpl
- Concrete implementation of DocumentParser interface
- Supports PDF, DOCX, TXT formats
- Extracts text from various document types

**Features**:
- Multiple format support
- Type validation
- Error handling

**Characteristics**:
- Depends on domain interfaces
- Contains framework-specific code
- Can be replaced without affecting business logic

### 4. Presentation Layer (`src/presentation/`)

**Purpose**: Handles user interface and user interaction.

#### StreamlitApp
- Streamlit-based web interface
- File upload and display
- Configuration management

**Features**:
- Drag-and-drop file upload
- Structured data display with tables
- JSON export functionality
- Error handling and user feedback

**Characteristics**:
- Depends on use cases
- Framework-specific (Streamlit)
- Can be replaced with different UI (e.g., FastAPI, Flask)

## Dependency Flow

```
Presentation → Use Cases → Domain ← Infrastructure
     ↓              ↓          ↑
     └──────────────┴──────────┘
```

**Key Points**:
- Dependencies point inward
- Inner layers don't know about outer layers
- Infrastructure implements domain interfaces
- Use cases orchestrate the flow

## Configuration Layer (`config/`)

**Purpose**: Centralized configuration management.

#### Settings
- Environment variable management
- Configuration validation
- Application constants

## Benefits of This Architecture

### 1. Testability
Each layer can be tested independently:
- **Domain**: Test entities and business rules
- **Use Cases**: Test with mock interfaces
- **Infrastructure**: Test implementations
- **Presentation**: Test UI interactions

### 2. Flexibility
Easy to change:
- Replace LiteLLM with another provider
- Switch from Streamlit to FastAPI
- Add new document formats
- Change data models

### 3. Maintainability
- Clear separation of concerns
- Easy to locate and fix bugs
- Simple to add new features
- Reduced coupling

### 4. Scalability
- Add new use cases easily
- Extend entities without breaking existing code
- Add new infrastructure implementations
- Scale different layers independently

## Example: Adding a New Feature

### Scenario: Add support for extracting CV photos

1. **Domain Layer**:
   - Add `photo_url: Optional[str]` to `PersonalInfo` entity

2. **Use Cases Layer**:
   - No changes needed (use case is generic)

3. **Infrastructure Layer**:
   - Update `LiteLLMService` prompt to extract photo information
   - Optionally create new `ImageExtractorService`

4. **Presentation Layer**:
   - Update UI to display photo
   - Add image upload capability

## Example: Changing LLM Provider

### Scenario: Switch from LiteLLM to OpenAI directly

1. **Domain Layer**: No changes (interface remains same)

2. **Use Cases Layer**: No changes

3. **Infrastructure Layer**:
   - Create new `OpenAIService` implementing `LLMService`
   - Update initialization in presentation

4. **Presentation Layer**:
   - Update service initialization
   - Change configuration variables

## Testing Strategy

### Unit Tests
- Test entities independently
- Test use cases with mock services
- Test infrastructure implementations

### Integration Tests
- Test use cases with real services
- Test end-to-end workflows

### UI Tests
- Test Streamlit interactions
- Test file upload and display

## Best Practices

1. **Always use interfaces**: Define contracts in domain, implement in infrastructure
2. **Keep entities pure**: No framework dependencies in domain
3. **Dependency injection**: Pass dependencies through constructors
4. **Error handling**: Handle errors at appropriate layers
5. **Validation**: Use Pydantic for data validation
6. **Configuration**: Centralize in config layer
7. **Testing**: Write tests for each layer

## Future Enhancements

Potential improvements maintaining clean architecture:

1. **Add caching**: Create `CacheService` interface in domain
2. **Add database**: Create `CVRepository` interface for storage
3. **Add authentication**: Create `AuthService` interface
4. **Add API layer**: Add FastAPI alongside Streamlit
5. **Add batch processing**: Create new use case for multiple CVs
6. **Add validation rules**: Extend domain entities with validators

## Summary

This architecture ensures:
- ✅ Separation of concerns
- ✅ Testability at all levels
- ✅ Flexibility to change implementations
- ✅ Maintainability and readability
- ✅ Scalability for future growth

The key is maintaining the dependency rule: **dependencies always point inward**, from outer layers to inner layers.
