# Fish completion for the offline dictionary. Installed via: ln -s $PWD/main.fish ~/.config/fish/conf.d/translator.fish
# (conf.d, not completions/: fish only autoloads completions for commands on $PATH, and we call ./main)
function __main_dict_words
    set -l tok (commandline -opc)
    argparse -i 'f/from=' 't/to=' -- $tok[2..] 2>/dev/null
    set -q argv[1]; and return  # a word is already typed: it's a sentence, argos translates it
    set -l args
    set -q _flag_f; and set -a args -f $_flag_f
    set -q _flag_t; and set -a args -t $_flag_t
    $tok[1] $args --complete (commandline -ct) 2>/dev/null
end
function __main_dict_langs
    set -l tok (commandline -opc)
    $tok[1] --pairs 2>/dev/null | string split - | sort -u
end
complete -c main -f
complete -c main -s f -l from -x -a '(__main_dict_langs)' -d 'source language'
complete -c main -s t -l to -x -a '(__main_dict_langs)' -d 'target language'
complete -c main -l pairs -d 'list language pairs'
complete -c main -a '(__main_dict_words)'
