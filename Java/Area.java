public class Area {
    double sideb;
    double sidel;
    double area;

    Area(double l, double b) {
        this.sidel = l;
        this.sideb = b;
        this.area = l * b;
    }


    Area(double r){
        this.area = 3.14*r*r;
    }

    void Area() {
        System.out.println("Area of Square/Rectangle: " + area);
    }

    void Area() {
        System.out.println("Area of Circle: " + area);
    }

    public static void main(String[] args) {
        Area sq = new Area(5,5);
        sq.sqArea();
        Area ci = new Area(5);
        ci.ciArea();
    }
}


