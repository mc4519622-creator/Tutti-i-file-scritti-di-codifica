import com.sun.jdi.Value;

import java.util.ArrayList;
import java.util.List;

//TIP To <b>Run</b> code, press <shortcut actionId="Run"/> or
// click the <icon src="AllIcons.Actions.Execute"/> icon in the gutter.
public class Main {
    public static void main(String[] args) {
        int value = 1;
        Centroid cnd = new Centroid(new Item(value));
        List<Centroid> allCentroids = new ArrayList<>();
        Centroid cnds = new Centroid(new Item(value + 1));
        allCentroids.add(cnd);
        allCentroids.add(cnds);
        Item itm = new Item(value, cnd, allCentroids);
        System.out.println("Item " + itm);
        System.out.println("Centroid " + cnd);
        System.out.println("Centroid" + cnds);
        System.out.println("Item from getFirst" + allCentroids.getFirst().items.toString());
        System.out.println("Centroid from getSecond" + allCentroids.getLast().items.toString());
        System.out.println("All Items " + allCentroids);


    }
}