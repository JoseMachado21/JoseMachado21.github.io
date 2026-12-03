"""Source content for both static language editions."""

SKILLS = {
    "Programming Languages": ("C#", "Java", "Kotlin", "Python", "C", "C++", "JavaScript"),
    "Frameworks & Development": (".NET", "Android SDK", "HTML5", "CSS3", "XML"),
    "Backend & Databases": ("REST APIs", "API Integration", "SQL", "NoSQL", "Supabase", "Firebase", "Firestore"),
    "Software Engineering": ("Object-Oriented Programming (OOP)", "Software Architecture", "UML", "SDLC", "Requirements Engineering", "Data Structures & Algorithms"),
    "Testing & Quality Assurance": ("JUnit", "Unit Testing", "Integration Testing", "Debugging"),
    "Development Tools": ("Git", "GitHub", "Android Studio", "Gradle", "Figma", "UI/UX Design", "Material Design"),
}

ICONS = {
    "C#": "csharp", ".NET": "dotnet", "Java": "java", "Kotlin": "kotlin", "Python": "python",
    "C": "c", "C++": "cplusplus",
    "JavaScript": "javascript", "Android SDK": "android", "Android Studio": "androidstudio",
    "HTML5": "html5", "CSS3": "css3", "XML": "xml", "Supabase": "supabase",
    "Firebase": "firebase", "Firestore": "firebase", "UML": "uml", "JUnit": "junit5",
    "Git": "git", "GitHub": "github", "Gradle": "gradle", "Figma": "figma", "Material Design": "materialdesign",
}
FEATURED_SKILLS = ("C#", ".NET", "Java", "Kotlin", "Python")

PROJECTS = [
    dict(
        id="inventory",
        kind=("Projeto profissional", "Professional project"),
        title=("Aplicação de Gestão de Inventário", "Inventory Management Application"),
        description=(
            "A LZ Soluções de Higiene precisava de uma aplicação à medida para gerir stocks e inventário. Liderei o desenvolvimento Android de ponta a ponta.",
            "LZ Soluções de Higiene needed a tailored application to manage stock and inventory. I led end-to-end Android development.",
        ),
        highlights=(
            ("Interface e lógica da aplicação para os processos de gestão de inventário.", "User interface and application logic for inventory workflows."),
            ("Integração de APIs REST e definição da arquitetura da base de dados na cloud.", "REST API integration and cloud database architecture."),
            ("Controlo de versões ao longo do desenvolvimento.", "Version control throughout development."),
        ),
        tech=("Android SDK", "REST APIs", "API Integration", "UI/UX Design"),
    ),
    dict(
        id="relivethepast",
        kind=("Projeto académico · Engenharia de Software", "Academic project · Software Engineering"),
        title=("ReliveThePast", "ReliveThePast"),
        description=(
            "Aplicação Android para explorar património cultural no mapa. A arquitetura modular cliente-servidor separa a interface, a lógica e os serviços externos.",
            "An Android application for exploring cultural heritage on a map. Its modular client–server architecture separates the interface, application logic and external services.",
        ),
        highlights=(
            ("Geolocalização e exploração de pontos de interesse com Google Maps e Google Places.", "Geolocation and point-of-interest exploration with Google Maps and Google Places."),
            ("Autenticação e persistência de dados na cloud com Firebase.", "Authentication and cloud data persistence with Firebase."),
            ("Interface em XML com Material Design, testes unitários com JUnit e testes de integração.", "XML layouts with Material Design, automated unit tests with JUnit and integration tests."),
        ),
        tech=("Kotlin", "Android SDK", "Firebase", "JUnit", "XML", "Material Design"),
        images=(
            ("assets/relive-map.webp", "Mapa de pontos de interesse", "Map of points of interest", 340, 683),
            ("assets/relive-detail.webp", "Detalhe de um ponto de interesse", "Point-of-interest details", 340, 686),
        ),
        links=(("Relatório académico (PDF)", "Academic report (PDF)", "docs/ReliveThePast.pdf"),),
    ),
    dict(
        id="portfolio",
        kind=("Projeto web", "Web project"),
        title=("Portefólio pessoal", "Personal Portfolio"),
        description=(
            "Site estático bilingue para apresentar projetos, experiência e documentação profissional, publicado no GitHub Pages.",
            "A bilingual static site for showcasing projects, experience and supporting documents, published on GitHub Pages.",
        ),
        highlights=(
            ("Design responsivo com temas claro e escuro.", "Responsive design with light and dark themes."),
            ("Páginas em português e inglês com HTML semântico e metadados próprios.", "Portuguese and English pages with semantic HTML and language-specific metadata."),
        ),
        tech=("HTML5", "CSS3", "JavaScript", "GitHub"),
        links=(
            ("Ver código no GitHub", "View source on GitHub", "https://github.com/JoseMachado21/JoseMachado21.github.io"),
            ("Ver portefólio", "View portfolio", "#top"),
        ),
    ),
]
