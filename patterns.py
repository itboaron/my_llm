PATTERN_LIBRARY = {
    "State": {
        "smell": "Multiple 'if (status == X)' checks in every method.",
        "example_input": "public void update() { if(s==1) start(); else if(s==2) stop(); }",
        "example_output": "interface State { void handle(); } class StartState implements State { ... }"
    },
    "Strategy": {
        "smell": "A single method with a giant switch/case to choose an algorithm.",
        "example_input": "public void sort(int[] arr, String type) { if(type=='fast') quicksort(arr); else bubble(arr); }",
        "example_output": "interface SortStrategy { void sort(int[] arr); } class QuickSort implements SortStrategy { ... }"
    }
}