# Desktop App - Briefcase Template

Desktop application built with Briefcase, Flask backend, and Vue.js frontend.

## Project Structure

```
├── frontend/          # Vue.js frontend (Vite)
│   ├── src/          # Vue.js source files
│   ├── public/       # Static assets
│   └── package.json  # Frontend dependencies
├── app/              # Python application
│   ├── backend/      # Backend (Flask)
│   │   ├── start.py  # Flask app factory
│   │   └── ui/       # Frontend build output (generated)
│   └── app.py        # Desktop app entry point
└── pyproject.toml    # Briefcase configuration
```

## Setup

### Backend Setup

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate it:

```bash
source .venv/bin/activate  # On macOS/Linux
# or
.venv\Scripts\activate  # On Windows
```

3. Install Briefcase:

```bash
pip install briefcase
```

Briefcase will automatically install all app dependencies from `pyproject.toml` when you run `briefcase dev`.

### Frontend Setup

1. Navigate to the frontend directory:

```bash
cd frontend
```

2. Install Node.js dependencies:

```bash
npm install
```

3. Build the frontend for production:

```bash
npm run build
```

This will build the Vue.js app and place the output in `app/backend/ui/dist/` for Flask to serve.

## Development

### Running in Development Mode

1. **Start the Flask backend:**

```bash
briefcase dev
```

2. **For frontend development with hot-reload** (in a separate terminal):

```bash
cd frontend
npm run dev
```

The frontend dev server runs on `http://localhost:5173` and proxies API requests to the Flask backend at `http://localhost:8080`.

### Building for Production

Before packaging the app, make sure to build the frontend:

```bash
cd frontend
npm run build
```

This creates the production build that Flask will serve.

## Packaging

1. Test the app in dev mode:

```bash
briefcase dev
```

2. Test the packaged version:

```bash
briefcase run
```

3. Create the installer:

```bash
briefcase package
```

## CI

the included _.github/workflows/ci.yml_ file will auto create the installer on github as an artifcat using github actions.

## FAQs

1. why don't you have a MacOS example:
   A: I don't use MacOs, sorry 🙏. However, the MacOs specific documentation is [here](https://briefcase.readthedocs.io/en/stable/reference/platforms/macOS/index.html). The only differences will be in the MacOs specific directives in the _pyproject.toml_ file. The most important stuf stays the same i.e. directory structure and basic flow of the _toml_ file. You can also modify the generic CI github actions file [here](https://briefcase.readthedocs.io/en/stable/how-to/ci.html#workflow-file-contents) to derive a MacOS specific version
