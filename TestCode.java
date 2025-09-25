package BADPACKAGE;  // Violation: uppercase package

public class TestCode {  // Violation: class name should be descriptive
    private int MAX_SIZE = 100;  // Violation: not all caps
    
    public String getData() {
        if (empty) {
            return null;  // Violation: returning null
        }
        return "data";
    }
    
    @Override
    public boolean equals(Object obj) {
        // implementation
        return true;
    }
    // Missing hashCode() - Violation
}