{ pkgs, lib, config, inputs, ... }:

{
  # https://devenv.sh/basics/
  env = {
    GREET = "League of Legends Stats Dashboard";
    DATABASE_URL = "postgresql://lol_user:lol_password@localhost:5432/league_stats";
    REDIS_URL = "redis://localhost:6379/0";
    API_HOST = "0.0.0.0";
    API_PORT = "8000";
    FRONTEND_PORT = "5173";
  };

  # https://devenv.sh/packages/
  packages = with pkgs; [
    git
    curl
    jq
  ];

  # https://devenv.sh/languages/
  languages = {
    python = {
      enable = true;
      version = "3.11";
      venv.enable = true;
      venv.requirements = ./backend/requirements.txt;
    };

    javascript = {
      enable = true;
      npm = {
        enable = true;
        install.enable = true;
      };
    };
  };

  # https://devenv.sh/services/
  services = {
    postgres = {
      enable = true;
      package = pkgs.postgresql_15;
      initialDatabases = [
        {
          name = "league_stats";
          schema = ./infrastructure/postgres/init.sql;
        }
      ];
      settings = {
        max_connections = 100;
        shared_buffers = "128MB";
      };
      listen_addresses = "127.0.0.1";
      port = 5432;
      initialScript = ''
        CREATE USER lol_user WITH PASSWORD 'lol_password';
        GRANT ALL PRIVILEGES ON DATABASE league_stats TO lol_user;
      '';
    };

    redis = {
      enable = true;
      port = 6379;
    };
  };

  # https://devenv.sh/processes/
  processes = {
    backend = {
      exec = "cd backend && python src/main.py";
    };
    frontend = {
      exec = "cd frontend && npm run dev";
    };
  };

  # https://devenv.sh/scripts/
  scripts = {
    hello.exec = ''
      echo "$GREET"
      echo "Backend API: http://localhost:$API_PORT"
      echo "Frontend: http://localhost:$FRONTEND_PORT"
      echo "PostgreSQL: localhost:5432"
      echo "Redis: localhost:6379"
    '';

    backend-shell.exec = ''
      cd backend && $SHELL
    '';

    frontend-shell.exec = ''
      cd frontend && $SHELL
    '';

    db-migrate.exec = ''
      cd backend && alembic upgrade head
    '';

    db-reset.exec = ''
      cd backend && alembic downgrade base && alembic upgrade head
    '';
  };

  enterShell = ''
    hello
    echo ""
    echo "Available commands:"
    echo "  devenv up       - Start all services (postgres, redis, backend, frontend)"
    echo "  backend-shell   - Open shell in backend directory"
    echo "  frontend-shell  - Open shell in frontend directory"
    echo "  db-migrate      - Run database migrations"
    echo "  db-reset        - Reset database"
    echo ""
  '';

  # https://devenv.sh/pre-commit-hooks/
  pre-commit.hooks = {
    nixpkgs-fmt.enable = true;
    shellcheck.enable = true;
  };
}
