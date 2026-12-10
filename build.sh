#!/usr/bin/env bash

# Global Constants
declare -r SRC_DIR="src"
declare -r TESTS_DIR="tests"
declare -r DOCS_DIR="docs"
declare -r DATABASE_DIR="database"
declare -r CONFIG_FILE="config/expense_tracker_config.yaml"

# TOOLS: A list of required tools. Edit as required.
declare -r TOOLS="git python pipenv mysql"

# Global Variables
declare _confirm=1

check_tools() {
	echo "Checking for required tools..."
	for tool in $TOOLS
	do
		command -v $tool &> /dev/null && \
		([ $_confirm -eq 1 ] && echo "$tool: OK" || true) || \
		(echo "$tool: MISSING"; exit 1);
	done
}

display_usage() {
	echo
	echo " Usage: "
	echo "   ./`basename $0` [ no argument | --checktools | --help | "
	echo "                --install | --runmain | --runtests | "
	echo "                --docstrings | --createdb | --dropdb | --resetdb ] "
	echo
	echo " Examples: "
	echo "   $0                # Default: --checktools and --help"
	echo "   $0 --checktools   # Check for required tools"
	echo "   $0 --help         # Show this message"
	echo "   $0 --install      # pipenv install --dev && pipenv install"
	echo "   $0 --runmain      # Run the app with $CONFIG_FILE"
	echo "   $0 --runtests     # pipenv run pytest $TESTS_DIR/"
	echo "   $0 --docstrings   # pipenv run pydocstyle $SRC_DIR/"
	echo "   $0 --createdb     # Create database, user, and tables"
	echo "   $0 --dropdb       # Drop database and user"
	echo "   $0 --resetdb      # --dropdb then --createdb"	
	echo
}

default_action() {
	check_tools
	display_usage
}

runtests() {
	pipenv run pytest $TESTS_DIR/
}

runmain() {
	if [[ "$OSTYPE" == "linux-gnu"* ]]; then
		pipenv run python3 $SRC_DIR/main.py -c $CONFIG_FILE
	elif [[ "$OSTYPE" == "darwin"* ]]; then
		pipenv run python3 $SRC_DIR/main.py -c $CONFIG_FILE
	elif [[ "$OSTYPE" == "msys"* || "$OSTYPE" == "cygwin"* ]]; then
		pipenv run python $SRC_DIR/main.py -c $CONFIG_FILE
	else
		echo "Unknown execution environment. "
		echo "Edit build.sh and add your os type to the runmain() method"
	fi
}

install() {
	pipenv install --dev
	pipenv install
}

check_doc_strings() {
	pipenv run pydocstyle -v $SRC_DIR/
}

create_database() {
	pushd $DATABASE_DIR
	./create_database.sh
	popd
}

drop_database() {
	pushd $DATABASE_DIR
	./drop_database.sh
	popd
}

process_arguments() {
	case $1 in
		--help) # Display usage and help screen
			display_usage
			;;
		--checktools) # Verify required tools are installed
			check_tools
			;;
		--runtests) # Run all tests
			runtests
			;;
		--runmain) # Run application
			runmain
			;;
		--install) # Install all packages listed in Pipfile
			install
			;;
		--docstrings) # Check source files for valid docstrings
			check_doc_strings
			;;
		--createdb) # Create database, user, and tables
			create_database
			;;
		--dropdb) # Drop database and user
			drop_database
			;;
		--resetdb) # Drop then create the database
			drop_database
			create_database
			;;			
		*)
			default_action
	esac
}

main() {
	process_arguments "$1"
	exit 0
}

# Call main() with all command-line arguments
main "$@"
